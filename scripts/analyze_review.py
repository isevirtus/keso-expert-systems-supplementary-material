"""Reproduce the second review and ESWA Section 5.4 from the two released CSVs.

G denotes the expert-driven GA and U the uniform GA. Input codes and output
keys follow the published data dictionary for compatibility with earlier releases."""
import argparse
from collections import Counter, defaultdict
import csv
from fractions import Fraction
import json
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "v2" / "paired_review"
TOL = 1e-12
NAMES = {"LLM_response1": "LLM", "Historical": "historical_team", "Uniform_GA": "uniform_GA"}
# Reported display differences. The private collaboration graph is not an input.
DISPLAY = {"P1", "P4", "P10", "P15", "P16"}


def check(condition, reason):
    if not condition:
        raise ValueError(reason)


def write_rows(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def decode(card):
    raw = card["raw_response"]
    origins = [card["team_a_origin"], card["team_b_origin"]]
    if card["project_id"] == "P11" and card["comparison_type"] == "Uniform_GA":
        check(origins == ["GA_refined_or_Uniform_GA_identical_composition"] * 2, "P11 sides")
    else:
        check(set(origins) == {"GA_refined", card["comparison_type"]}, card["row_id"])
    if raw == "No meaningful preference; either team would be acceptable":
        result = "Equivalent"
    else:
        side = raw[0]
        check(side in ("A", "B") and origins[0] != origins[1], raw)
        origin = origins[side == "B"]
        degree = {" clearly preferable": "clear",
                  " slightly preferable, but both acceptable": "slight"}[raw[1:]]
        result = ("GA_" if origin == "GA_refined" else "Comparator_") + degree
    both = result == "Equivalent" or result.endswith("_slight")
    check(result == card["normalized_result"] and
          str(both).lower() == card["both_teams_acceptable"].lower(), card["row_id"])
    return result, both


def review(cards):
    check(len(cards) == len({r["row_id"] for r in cards}) ==
          len({(r["comparison_type"], r["project_id"]) for r in cards}) == 40,
          "Duplicate or missing cards")
    counts = {key: Counter() for key in NAMES}
    subset = Counter()
    paired = {}
    for c in cards:
        result, both = decode(c)
        kind, project = c["comparison_type"], c["project_id"]
        counts[kind][result] += 1
        if kind == "LLM_response1" and project not in DISPLAY:
            subset["cards"] += 1
            subset["both_explicit"] += int(both)
        if kind == "Uniform_GA":
            paired[project] = (c["row_id"], result)
    rows = []
    for name, cnt in counts.items():
        slight = cnt["GA_slight"] + cnt["Comparator_slight"]
        rows.append(dict(comparison_condition=NAMES[name], comparison_cards=sum(cnt.values()),
                         refined_ga_preferred=cnt["GA_clear"] + cnt["GA_slight"],
                         comparator_preferred=cnt["Comparator_clear"] + cnt["Comparator_slight"],
                         equivalent=cnt["Equivalent"], both_acceptable=slight + cnt["Equivalent"],
                         slight_preference_both_acceptable=slight,
                         no_meaningful_preference_both_acceptable=cnt["Equivalent"],
                         identical_composition_control=int(name == "Uniform_GA"),
                         evidence_level="row_level_recalculation", refined_clear=cnt["GA_clear"],
                         refined_slight=cnt["GA_slight"], comparator_slight=cnt["Comparator_slight"],
                         comparator_clear=cnt["Comparator_clear"]))
    check([x["comparison_cards"] for x in rows] == [16, 12, 12], "Unexpected strata")
    return rows, paired, dict(subset)


def score(r, w=5):
    x, y = sorted((float(r["AT"]), float(r["AC"])))
    return (w*x+y)/(w+1)


def sign(delta):
    return int(delta > TOL) - int(delta < -TOL)


def winner(rows):
    check(len(rows) == len({int(r["seed"]) for r in rows}) == 30, "Seed coverage")
    # No rounding or tolerance in the original best-run rule.
    best = max(rows, key=lambda r: (float(r["own_score"]), -int(r["seed"])))
    check([r for r in rows if r["selected_in_source"] == "1"] == [best],
          "Own-objective selection differs from archive")
    return best


def pair_rows(runs, cards):
    groups = defaultdict(list)
    for r in runs:
        check(r["must_ok"] == "1" and int(r["size"]) > 0, "Invalid source flag")
        check(abs(score(r)-float(r["AE"])) <= TOL, "V2 aggregation mismatch")
        if r["method"] == "G":
            check(abs(score(r)-float(r["own_score"])) <= TOL, "G objective mismatch")
        groups[r["project"], r["method"]].append(r)
    check(set(groups) == {(p, m) for p in cards for m in "GU"}, "Project join")
    pairs = []
    directions = {}
    for p in sorted(cards, key=lambda s: int(s[1:])):
        card, judgment = cards[p]
        gr, ur = groups[p, "G"], groups[p, "U"]
        check(len({r["size"] for r in gr + ur}) == 1, p)
        g, u = winner(gr), winner(ur)
        identical = g["roster_code"] == u["roster_code"]
        check(identical == (p == "P11"), "Unexpected identical composition")
        # Keep the released decimal inputs exact when solving the inequalities.
        gm, gM = sorted((Fraction(g["AT"]), Fraction(g["AC"])))
        um, uM = sorted((Fraction(u["AT"]), Fraction(u["AC"])))
        a, b = gm-um, gM-uM
        if judgment != "Equivalent":
            factor = 1 if judgment.startswith("GA_") else -1
            directions[p] = (factor*a, factor*b)
        below = Counter(sign(score(r)-score(u)) for r in gr)
        extra = max(ur, key=lambda r: (score(r), -int(r["seed"])))
        pairs.append(dict(project=p, card=card, judgment=judgment, identical=identical,
                          calibrated_seed=g["seed"], uniform_seed=u["seed"],
                          AT_G=g["AT"], AC_G=g["AC"], V2_G=score(g),
                          AT_U=u["AT"], AC_U=u["AC"], V2_U=score(u),
                          delta_min=float(a), delta_max=float(b),
                          weight_tie_ge_1=float(-b/a) if a and -b/a >= 1 else "",
                          order_at_5=sign(score(g)-score(u)), order_at_1=sign(score(g,1)-score(u,1)),
                          runs_G_below_U=below[-1], runs_G_tied_U=below[0], runs_G_above_U=below[1],
                          max_V2_among_U_runs=score(extra), seed_max_V2_among_U=extra["seed"],
                          feasible_better_than_G=score(extra) > score(g)+TOL))
    return pairs, directions


def sensitivity(directions):
    lower, upper, impossible = {}, {}, []
    for p, (a, b) in directions.items():
        if a <= 0 and a+b <= 0:
            impossible.append(p)
        elif a and -b/a >= 1:
            (lower if a > 0 else upper)[p] = -b/a
    lo, hi = max(lower.values()), min(upper.values())
    check(1 < lo < hi, "No common open interval for remaining directions")

    def matches(w):
        return [p for p, (a, b) in directions.items() if a*w+b > 0]

    mid = matches((lo+hi)/2)
    check(len(mid) + len(impossible) == len(directions), "Unverified interval")
    return dict(directional_pairs=len(directions), agrees_at_5=matches(5), agrees_at_1=matches(1),
                impossible_at_any_w_ge_1=impossible,
                strict_lower={k: float(v) for k, v in lower.items()},
                strict_upper={k: float(v) for k, v in upper.items()},
                open_interval_for_all_remaining=[float(lo), float(hi)], matches_inside=mid)


def frequencies(rows):
    return dict(projects=len(rows), runs=sum(r["runs_G_"+k+"_U"] for r in rows
                                            for k in ("below", "tied", "above")),
                runs_below=sum(r["runs_G_below_U"] for r in rows),
                projects_with_run_below=sum(r["runs_G_below_U"] > 0 for r in rows))


def reproduce(source, out, verify=False):
    cards, runs = read(source/"judgments.csv"), read(source/"runs.csv")
    counts, paired, subset = review(cards)
    pairs, directions = pair_rows(runs, paired)
    stats = dict(cards=len(cards), both_explicit=sum(r["both_acceptable"] for r in counts),
                 llm_excluding_reported_display_changes=subset, run_records=len(runs),
                 calibrated_selected_higher=sum(r["order_at_5"] == 1 for r in pairs),
                 selected_ties=sum(r["order_at_5"] == 0 for r in pairs),
                 weight_diagnostic=sensitivity(directions), calibrated_runs=frequencies(pairs),
                 excluding_identical_control=frequencies([r for r in pairs if not r["identical"]]),
                 additional_feasible_counterexamples=[r["project"] for r in pairs
                                                      if r["feasible_better_than_G"]])
    fields = ("project", "card", "judgment", "AT_G", "AC_G", "V2_G", "AT_U", "AC_U", "V2_U")
    # The table shows reversals of the score order at w=1 vs 5 and impossible directions.
    table = [{k: (f"{float(r[k]):.5f}" if k in fields[3:] else r[k]) for k in fields}
             for r in pairs if r["project"] in directions and
             (r["order_at_1"] != r["order_at_5"] or
              r["project"] in stats["weight_diagnostic"]["impossible_at_any_w_ge_1"])]
    targets = {"practitioner_revalidation_summary.csv": DATA.parent, "pairs.csv": DATA,
               "table7.csv": DATA, "summary.json": DATA}
    check(all((out/name).resolve() != (folder/name).resolve() for name, folder in targets.items()),
          "Choose a separate output directory")
    write_rows(out/"practitioner_revalidation_summary.csv", counts)
    write_rows(out/"pairs.csv", pairs)
    write_rows(out/"table7.csv", table)
    (out/"summary.json").write_text(json.dumps(stats, indent=2, sort_keys=True)+"\n",
                                    encoding="utf-8", newline="\n")
    if verify:
        for name, folder in targets.items():
            check((out/name).read_bytes() == (folder/name).read_bytes(), f"Mismatch in {name}")
    return stats


def verify_review():
    with TemporaryDirectory() as tmp:
        reproduce(DATA, Path(tmp), True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input-dir", type=Path, default=DATA)
    p.add_argument("--output-dir", type=Path, default=ROOT/"reproduced"/"review")
    p.add_argument("--check", action="store_true", help="Compare all four outputs byte for byte")
    args = p.parse_args()
    print(json.dumps(reproduce(args.input_dir, args.output_dir, args.check), indent=2))
