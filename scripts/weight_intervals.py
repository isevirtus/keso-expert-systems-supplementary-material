"""Find the range of w >= 1 preserving at least one weight-5 winner per pool.

Use Python 3.10+ with the included CSVs. No network, personal data, or optimizer
is needed. Input CSVs originate from isevirtus/keso-expert-systems-supplementary-material,
commit da2a58d5fab73bf8f8480880df5484390515b5b5, data/v2/evaluator_sensitivity/.
"""
import argparse
import csv
from collections import defaultdict
from fractions import Fraction as Q
from hashlib import sha1
from pathlib import Path

HERE = Path(__file__).resolve().parent
INPUT_HASHES = {
    "inputs.csv": "c287b44aa45091bb9c0a9b2415596ceec8a5f300",
    "weight_sensitivity.csv": "a62bcaa6bf2eab94c239528c2fa5b4a1e0a7a02e",
}


def read(folder, name):
    path = folder / name
    # Match the line endings of each pinned blob on all platforms.
    data = path.read_bytes().replace(b"\r\n", b"\n")
    if name == "inputs.csv":
        data = data.replace(b"\n", b"\r\n")
    git_blob = b"blob %d\0" % len(data) + data
    if sha1(git_blob).hexdigest() != INPUT_HASHES[name]:
        raise ValueError(f"Input differs from released Git blob: {name}")
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def value(pair, w):
    return (w * min(pair) + max(pair)) / (w + 1)


def best(pool, w):
    scores = {i: value(pair, w) for i, pair in pool.items()}
    highest = max(scores.values())
    return {i for i, s in scores.items() if s == highest}


def bounds(pool, reference):
    # A winner i is retained when (m_i - m_j) w >= M_j - M_i for all j.
    # Every reference winner's feasible interval contains 5, so their union
    # has no gaps. Assume w is finite and represent an unbounded end by None.
    intervals = []
    for i in reference:
        m, M = sorted(pool[i])
        lo, hi = Q(1), None
        for pair in pool.values():
            n, N = sorted(pair)
            if m > n:
                lo = max(lo, (N - M) / (m - n))
            elif m < n:
                crossing = (N - M) / (m - n)
                hi = crossing if hi is None else min(hi, crossing)
            else:
                assert M >= N
        assert lo <= 5 and (hi is None or 5 <= hi)
        intervals.append((lo, hi))
    upper = [hi for _, hi in intervals]
    return min(lo for lo, _ in intervals), None if None in upper else max(upper)


def inside(interval, w):
    lo, hi = interval
    return lo <= w and (hi is None or w <= hi)


def record_indices(rows, w):
    # Separate check using the published stable ordering of 60 float records.
    scores = [value((float(r["AT_final"]), float(r["AC_final"])), w) for r in rows]
    top = max(scores)
    ties = {r["candidate_id"] for r, s in zip(rows, scores) if top - s <= 1e-12}
    return scores.index(top), ties


def fmt(w):
    return "unbounded" if w is None else f"{float(w):.12f}"


def ids(x):
    return " ".join(sorted(x))


def write(path, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        out = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input-dir", type=Path, default=HERE.parent / "data/v2/evaluator_sensitivity")
    ap.add_argument("--output-dir", type=Path, default=HERE.parent / "reproduced/intervals")
    args = ap.parse_args()
    if not __debug__:
        raise SystemExit("Run without -O to enable verification.")
    rows = read(args.input_dir, "inputs.csv")
    published = read(args.input_dir, "weight_sensitivity.csv")
    assert len(rows) == len({r["sample_id"] for r in rows}) == 960
    groups, pools = defaultdict(list), defaultdict(dict)
    for r in rows:
        p, i = r["project"], r["candidate_id"]
        groups[p].append(r)
        pair = Q(r["AT_final"]), Q(r["AC_final"])
        assert min(pair) >= 0 and max(pair) <= 1
        assert abs(value(pair, 5) - Q(r["AE_recorded_v2"])) <= Q("1e-12")
        # Do not merge different teams just because they have the same scores.
        assert pools[p].setdefault(i, pair) == pair
    projects = [f"P{i}" for i in range(1, 17)]
    assert set(pools) == set(projects) and all(len(g) == 60 for g in groups.values())
    assert sum(map(len, pools.values())) == 726
    ref = {p: best(pools[p], 5) for p in projects}
    ranges = {p: bounds(pools[p], ref[p]) for p in projects}
    lower = max(a for a, _ in ranges.values())
    upper = min(b for _, b in ranges.values() if b is not None)
    summary, pairs = [], []
    for p in projects:
        pool, winners = pools[p], ref[p]
        lo, hi = ranges[p]
        for edge, point in (("lower", lo), ("upper", hi)):
            if point is None or (edge == "lower" and lo == 1):
                continue
            at_edge = best(pool, point)
            assert at_edge & winners and at_edge - winners
            outside = (1 + point) / 2 if edge == "lower" else point + 1
            assert not (best(pool, outside) & winners)
            for i in sorted(at_edge):
                a, c = pool[i]
                pairs.append(dict(project=p, edge=edge, w=fmt(point), candidate_id=i,
                    role="reference" if i in winners else "tied_competitor",
                    AT=float(a), AC=float(c), F5=fmt(value((a, c), 5))))
        for w in (Q(1), Q(3), Q("4.6"), lower, Q(5), upper, Q("5.1"), Q(7), Q(9)):
            assert bool(winners & best(pool, w)) == inside(ranges[p], w)
        summary.append(dict(project=p, records=len(groups[p]), teams=len(pool),
            reference_ids=ids(winners), lower=fmt(lo), upper=fmt(hi),
            lower_exact=str(lo), upper_exact="unbounded" if hi is None else str(hi),
            other_top_at_lower=ids(best(pool, lo) - winners),
            other_top_at_upper="" if hi is None else ids(best(pool, hi) - winners)))
    tests = []
    for r in published:
        w = int(r["weight_min"])
        assert int(r["weight_max"]) == 1
        stable, tolerant, exact = [], [], []
        for p in projects:
            a, ta = record_indices(groups[p], 5)
            b, tb = record_indices(groups[p], w)
            if a == b:
                stable.append(p)
            if ta & tb:
                tolerant.append(p)
            if inside(ranges[p], w):
                exact.append(p)
        assert stable == tolerant == exact
        assert len(exact) == int(r["top1_same_projects"])
        tests.append(dict(w=w, published=r["top1_same_projects"],
            first_record=len(stable), tolerance_1e_12=len(tolerant),
            exact_interval=len(exact), changed=" ".join(p for p in projects if p not in exact)))
    assert len(tests) == 5
    args.output_dir.mkdir(parents=True, exist_ok=True)
    write(args.output_dir / "intervals.csv", summary)
    write(args.output_dir / "boundary_teams.csv", pairs)
    write(args.output_dir / "grid_check.csv", tests)
    # Invert only AC_final = .5 + .5*(AC_raw-.5). Keep V2 AT and w=5 fixed.
    scale = []
    for p in projects:
        for label in ("all", "GA_corrected"):
            records = [r for r in groups[p] if label == "all" or r["generator"] == label]
            assert len(records) == (60 if label == "all" else 30)
            fixed = {r["candidate_id"]: pools[p][r["candidate_id"]] for r in records}
            raw = {i: (a, 2*c-Q("0.5")) for i, (a, c) in fixed.items()}
            assert all(0 <= c <= 1 for a, c in raw.values())
            def top_ids(d):
                scores = {i: value(pair, 5) for i, pair in d.items()}
                high = max(scores.values())
                return {i for i, v in scores.items() if high-v <= Q("1e-12")}
            before, after = top_ids(raw), top_ids(fixed)
            scale.append(dict(project=p, pool=label, records=len(records),
                              raw_top=ids(before), compressed_top=ids(after),
                              disjoint=int(not before & after)))
    write(args.output_dir / "collaboration_scale.csv", scale)
    print(f"All-project intersection [{fmt(lower)}, {fmt(upper)}] (rounded)")
    print("Projects robust to all w >= 1:", " ".join(p for p in projects if ranges[p] == (1, None)))
    for w in (Q("4.6"), Q("5.1")):
        print(f"At {float(w)} the reference winner set is lost in",
              ids(p for p in projects if not inside(ranges[p], w)))
    print("Verified all published grid counts. Three checks agree on project membership.")


if __name__ == "__main__":
    main()
