"""Import public evidence for the expert-driven GA (G) and uniform GA (U).

Workbook names are literal source identifiers. Requires openpyxl 3.1.5."""
import argparse
import ast
import csv
import hashlib
from pathlib import Path

from analyze_review import write_rows, check

ROOT = Path(__file__).resolve().parents[1]
WORKBOOK = "f517bc0c83f5f8f3a30cb60430907d9d426d62bf1440d5f8b9e8622b17f6c5f7"
CROSSWALK = "a5131ba6aaae4b4bd84dac34c7d4d7e295508e849746a6ba512ef0a655aafb03"


def load_sheet(book, name):
    it = iter(book[name].values)
    names = next(it)
    return [dict(zip(names, row)) for row in it if row[0]]


def members(text):
    values = ast.literal_eval(text)
    check(len(values) == len(set(values)), "duplicate team member")
    return frozenset(values)


def extract(workbook, crosswalk, out):
    import openpyxl
    for path, digest in [(workbook, WORKBOOK), (crosswalk, CROSSWALK)]:
        check(hashlib.sha256(path.read_bytes()).hexdigest() == digest,
              f"Source differs from pinned file: {path}. Use the raw download.")
    with crosswalk.open(encoding="utf-8-sig", newline="") as f:
        original = list(csv.DictReader(f))
    check(len(original) == 40 and all(c["open_comment_present"] == "false" for c in original),
          "Unexpected review size or comment status")
    fields = ("row_id", "project_id", "comparison_type", "team_a_origin",
              "team_b_origin", "raw_response", "normalized_result", "both_teams_acceptable")
    cards = [{k: c[k] for k in fields} for c in original]
    projects = {c["project_id"] for c in cards if c["comparison_type"] == "Uniform_GA"}
    check(len(projects) == 12, "Expected twelve paired projects")
    book = openpyxl.load_workbook(workbook, read_only=True, data_only=True)
    try:
        project = {r["project"]: r for r in load_sheet(book, "Per-Project Results")}
        rows = []
        # Project-local labels preserve composition equality without distributing members.
        codes = {p: {} for p in projects}
        for method, label, key, flag, suffix, prefix in [
            ("G", "Calibrated", "fitness_search", "feasible_must", "_compressed",
             "GA_calibrated_refined_"),
            ("U", "Uniform", "fitness_uniform_raw", "all_must_ok", "_refined_surrogate",
             "GA_uniform_selected_refined_"),
        ]:
            selected = {r["project"]: r for r in load_sheet(book, f"GA {label} Selected")}
            runs = load_sheet(book, f"GA {label} Runs")
            for p in sorted(projects, key=lambda x: int(x[1:])):
                group = sorted((r for r in runs if r["project"] == p), key=lambda r: r["seed"])
                check(len(group) == len({r["seed"] for r in group}) == 30, p)
                chosen = selected[p]
                selected_seed = chosen["seed" if method == "G" else "selected_seed_uniform"]
                selected_team = members(chosen["team" if method == "G" else "selected_team_uniform"])
                for r in group:
                    team = members(r["team"])
                    check(len(team) == project[p]["team_size"] and r[flag] is True,
                          f"Invalid team or recorded Must flag in {p}")
                    code = codes[p].setdefault(team, f"{p}-R{len(codes[p])+1:03d}")
                    selected_run = r["seed"] == selected_seed
                    if selected_run:
                        check(selected_team == team, f"Selected team mismatch in {p}")
                        for component in ("AT", "AC", "AE"):
                            check(abs(r[component+suffix] - project[p][prefix+component]) <= 1e-12,
                                  f"{component} differs from project summary in {p}")
                    rows.append(dict(project=p, method=method, seed=r["seed"],
                                     roster_code=code, size=len(team), must_ok=int(r[flag]),
                                     own_score=r[key], AT=r["AT"+suffix], AC=r["AC"+suffix],
                                     AE=r["AE"+suffix], selected_in_source=int(selected_run)))
    finally:
        book.close()
    write_rows(out / "judgments.csv", cards)
    write_rows(out / "runs.csv", rows)
    print(f"Exported {len(cards)} judgments and {len(rows)} run records to {out}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    parser.add_argument("crosswalk", type=Path)
    parser.add_argument("--output-dir", type=Path, default=ROOT / "reproduced" / "review-inputs")
    args = parser.parse_args()
    extract(args.workbook, args.crosswalk, args.output_dir)
