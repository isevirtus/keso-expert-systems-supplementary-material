"""Reproduce calibration and the additional KESO analyses with Python 3.10+.
Use --check to compare the results with the archived JSON. No network, optimizer
or private personnel data required. Reads only the supplied CSVs.
"""
import argparse
import csv
import json
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "v2"
EXPECTED = DATA / "calibration" / "design_checks.json"
TOL = Q(1, 10**12)


def rows(path):
    with (DATA / path).open(encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def group(records, key):
    result = defaultdict(list)
    for row in records:
        result[row[key]].append(row)
    return result


def dot(a, b):
    return sum(i*j for i, j in zip(a, b, strict=True))


def solve(gram):
    """Solve a small augmented normal system, skipping dependent columns."""
    for j in range(len(gram)):
        pivot = next((i for i in range(j, len(gram)) if gram[i][j]), None)
        if pivot is None:
            return None
        gram[j], gram[pivot] = gram[pivot], gram[j]
        gram[j] = [v/gram[j][j] for v in gram[j]]
        for i in range(len(gram)):
            if i != j:
                gram[i] = [a - gram[i][j]*b for a, b in zip(gram[i], gram[j])]
    return [r[-1] for r in gram]


def refit(matrix, targets):
    """Exhaust independent supports for this six-row problem, in exact arithmetic."""
    n = len(matrix[0])
    cols = list(zip(*matrix))
    best = None
    for size in range(min(len(matrix), n)+1):
        for active in combinations(range(n), size):
            system = [[dot(cols[i], cols[j]) for j in active] + [dot(cols[i], targets)]
                      for i in active]
            fit = solve(system)
            if fit is None or any(x < 0 for x in fit):
                continue
            beta = [Q(0)] * n
            for i, x in zip(active, fit):
                beta[i] = x
            err = sum((dot(beta, r)-y)**2 for r, y in zip(matrix, targets))
            if best is None or err < best[0]:
                best = err, beta
    return best[1]


def calibration():
    cases = rows("calibration/examples.csv")
    assert len(cases) == 6
    design1, design2, target = [], [], []
    for r in cases:
        m, s, c = [int(r[k+"_count"]) for k in ("must", "should", "could")]
        x, s, c = Q(m > 0), Q(s > 0), Q(c > 0)
        r2, r3, r4 = [Q(m >= j) for j in (2, 3, 4)]
        design1.append([Q(1), x, r2, x*s, x*c*(1-s)])
        # w_S = w_C + d, d >= 0, so the last two columns multiply w_C and d.
        design2.append([Q(1), x, r2, r3, r4, x*(s+c), x*s])
        target.append(Q(8-int(r["rank"]), 7))
        assert abs(target[-1] - Q(r["target"])) <= TOL
    result = {}
    for name, X in (("v1", design1), ("v2", design2)):
        # Independent refit. Only the corrected fit imposes w_S >= w_C.
        beta = refit(X, target)
        if name=="v1":
            labels = ["b","Must","R2","Must_Should","Must_Could_uncovered_Should"]
            # Reproduce the original table at the recorded six-decimal precision.
            pred_beta = [round(v, 6) for v in beta]
        else:
            labels = ["b","Must","R2","R3","R4","Could","Should_minus_Could"]
            pred_beta = beta
        pred = [min(Q(1), max(Q(0),dot(x,pred_beta))) for x in X]
        assert all(abs(p-Q(r[name+"_recorded"])) <= TOL for r,p in zip(cases, pred))
        correct = 0
        strict = 0
        ties = 0
        for i, j in combinations(range(6), 2):
            dy, df = target[i]-target[j], pred[i]-pred[j]
            if dy:
                strict += 1
                correct += int(dy*df > 0)
            else:
                ties += int(df == 0)
        result[name] = dict(refit={k:str(v) for k,v in zip(labels,beta)},
                            predictions=[float(v) for v in pred],
                            mse=float(mean((a-b)**2 for a,b in zip(target,pred))),
                            strict_agreements=correct, strict_pairs=strict,
                            ties_reproduced=ties)
    return result


def terms(row, suffix=""):
    return sorted([Q(row["AT"+suffix]),Q(row["AC"+suffix])])


def score(pair, w):
    return (w*pair[0]+pair[1])/(w+1)


def paired():
    cards=rows("paired_review/judgments.csv")
    runs=rows("paired_review/runs.csv")
    choices={x["project_id"]:x["normalized_result"] for x in cards if x["comparison_type"]=="Uniform_GA"}
    assert len(cards)==40 and len(runs)==720 and len(choices)==12
    assert all(abs(score(terms(x),5)-Q(x["AE"]))<=TOL for x in runs)
    constraints={}
    missed=0
    for p, data in group(runs, "project").items():
        methods=group(data,"method")
        def selected(items):
            assert len(items)==30 and all(t["must_ok"]=="1" for t in items)
            best=max(items,key=lambda t:(Q(t["own_score"]),-int(t["seed"])))
            assert [t for t in items if t["selected_in_source"]=="1"]==[best]
            return terms(best)
        g,u=selected(methods["G"]),selected(methods["U"])
        missed+=sum(score(terms(t),5)<score(u,5)-TOL for t in methods["G"])
        if choices[p]=="Equivalent":
            continue
        sign=1 if choices[p].startswith("GA_") else -1
        constraints[p]=(sign*(g[0]-u[0]),sign*(g[1]-u[1]))
    # A directional judgment holds for a*w+b>0, w>=1.
    impossible=[p for p,(a,b) in constraints.items() if a<=0 and a+b<=0]
    lower=max([Q(1)]+[-b/a for a,b in constraints.values() if a>0])
    upper=min(-b/a for a,b in constraints.values() if a<0 and a+b>0)
    assert lower < upper and impossible==["P7"]
    matches={str(w):[p for p,(a,b) in constraints.items() if a*w+b>0] for w in (5,1)}
    p7={x["row_id"]:[x["comparison_type"],x["normalized_result"]] for x in cards if x["project_id"]=="P7"}
    return dict(acceptable=sum(x["both_teams_acceptable"]=="true" for x in cards),
                directions=choices, matched=matches, omitted_as_impossible=impossible,
                open_interval=[float(lower),float(upper)], shortfalls=missed, P7=p7,
                clear_for_alternative=sum(x["normalized_result"]=="Comparator_clear" for x in cards)), lower,upper


def impact(lower,upper):
    """Validate membership across the whole interval. After multiplication by
    w+1, a difference of scores minus a fixed tolerance is affine in w.
    """
    result={}
    for p,rows_p in group(rows("evaluator_sensitivity/inputs.csv"),"project").items():
        pool={r["candidate_id"]:terms(r,"_final") for r in rows_p}
        assert all(pool[r["candidate_id"]]==terms(r,"_final") for r in rows_p)
        def leaders(w):
            scores={i:score(t,w) for i,t in pool.items()}
            high=max(scores.values())
            return {i for i,s in scores.items() if high-s<=TOL}
        old=leaders(5)
        stable=old & leaders(lower) & leaders(upper)
        witnesses={}
        if not stable:
            for i in sorted(old):
                rivals=[j for j in pool if all(score(pool[j],w)>score(pool[i],w)+TOL
                                               for w in (lower,upper))]
                assert rivals, "Subdivide interval before drawing any conclusion"
                witnesses[i]=sorted(rivals)[0]
        result[p]=dict(initial=sorted(old), retained=sorted(stable),
                       rivals_beating_initial_at_both_bounds=witnesses)
    return result


def timing():
    k8=[x for x in rows("scalability_b0/comparison.csv") if int(x["team_size_k"])==8]
    assert len(k8)==12
    result={}
    for tag, cases in (("primary",k8),("sensitivity_without_P10",[x for x in k8 if x["project"]!="P10"])):
        result[tag]=dict(n=len(cases),**{s:round(float(mean(Q(r[s]) for r in cases)),6)
                                      for s in ("milp_time_s","ga_total_time_s")})
    return result


def results():
    a,lo,hi=paired()
    change=impact(lo,hi)
    return dict(calibration=calibration(), reviewed_pairs=a, interval_evidence=change,
                changed=sorted([p for p,r in change.items() if not r["retained"]],key=lambda x:int(x[1:])),
                k8_seconds=timing())


def verify():
    assert results()==json.loads(EXPECTED.read_text(encoding="utf-8"))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args=parser.parse_args()
    if args.check:
        if not __debug__:
            raise SystemExit("Run checks without -O.")
        verify()
        print("Calibration, paired judgments, interval and timing checks passed.")
    else:
        print(json.dumps(results(),indent=2))
