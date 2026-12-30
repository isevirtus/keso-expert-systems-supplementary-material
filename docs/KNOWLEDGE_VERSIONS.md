# Knowledge versions and refinement evidence

KESO makes the versioned knowledge specification authoritative. A Bayesian
network (BN), a lightweight evaluator, and an optimization model are realizations
of that specification; their software versions must be recorded separately.

## Two different changes

| Transition | What changes | Evidence in this package |
|---|---|---|
| V1 BN to V1 surrogate | Executable representation; the V1 policy remains the reference | RQ2 pointwise and decision fidelity; RQ2 evaluator-call runtime |
| V1 to V2 | Technical-priority semantics, useful Must redundancy levels, and AC scale | Change-impact record below, reported preference-order aggregates, and V2 GA/MILP baseline and configuration-level scalability summaries |

The V1 surrogate is optional. Keeping the V1 BN is a supported design choice.
V2 was implemented with a lightweight evaluator by choice, not because its
knowledge changes require abandoning a BN. A BN could encode V2, but no
executed V2 BN-versus-surrogate equivalence or runtime experiment is released
here. V1 approximation accuracy must not be attributed to V2.

## Optimizer choice is a separate decision

The selected knowledge version defines the objective and feasibility rules.
A GA, an exact MILP solver, or another compatible engine can optimize that
specification. Either GA or MILP can supply the recommendation directly;
running both is optional. A MILP formulation is not an evolutionary algorithm,
and a time-limited exact-solver invocation may return a feasible incumbent
without certifying optimality. Optimizer selection and configuration do not
change the policy version unless the represented objective or constraints change.

The GA/MILP experiments assess the implementations used in this study. They
do not evaluate every engine permitted by the KESO process. BN/surrogate
fidelity and optimizer solution quality are distinct questions.

## Change-impact record

| Change | Diagnostic observation | V2 rule | Affected artifacts | Validation evidence |
|---|---|---|---|---|
| AT priority composition and Must redundancy | In V1, increasing Should coverage reduced the Could contribution through a `(1 - cS)` interaction | Independent Must-gated Should and Could terms; distinguish Must redundancy at two and three members; retain four-member redundancy with zero weight | Coverage specification, feature calculation, evaluator, GA fitness, MILP formulation, recommendation explanations | Same six elicited scenarios: 13/14 orderings in V1, 14/14 in V2; nonnegative coefficients support coordinatewise monotonicity |
| AC operational scale | AC spanned a broader observed range than AT and could introduce implicit weighting in AE | `AC_V2 = 0.5 + 0.5 * (AC_V1 - 0.5)` | AC transformation, evaluator, MILP coefficients and bounds, reported score decomposition | Order-preserving global transformation, unchanged center, half the original distances; V2 optimization re-evaluation |

The manager ordered six examples. The numerical distances are a modeling choice. Each target is `(8-rank)/7`, retaining the labels 1, 2, 4, 5, 5, 8. The [source index](EXTERNAL_ARTIFACTS.md) links the calibration record. In the [released examples](../data/v2/calibration/examples.csv), C1 through C6 are local identifiers in that order. The new regression checks use these cases. The original `refinement_summary.csv` remains an aggregate record.

Let M, S and C indicate positive counts and let Rj indicate a Must count of at least j. The V1 reconstruction fits `(1, M, R2, M*S, M*C*(1-S))` by nonnegative least squares. Coefficients rounded to six decimals reproduce the V1 records. V2 uses `(1, M, R2, R3, R4, M*S, M*C)` and additionally requires the Should coefficient to be at least the Could coefficient. The fitted V2 coefficients are `(0, 0, 75/182, 47/182, 0, 3/13, 3/13)`. The comparison of selected teams did not supply targets.

Run `python scripts/check_design.py --check`. The recomputed mean squared errors are 0.00170 and 0.00353. V1 and V2 reproduce 13 and 14 of 14 strict judgments respectively. Neither reproduces the tie between C4 and C5. The same six cases informed the fit and this check.

## Technical-priority specification

For each technical dimension, let `cM`, `cS`, and `cC` be the fractions of
Must, Should, and Could requirements covered by at least one team member.
Let `r2M`, `r3M`, and `r4M` be the fractions of Must requirements covered by
at least two, three, and four members. They are cumulative thresholds, not
mutually exclusive counts. With two or more active priorities:

```text
V1 = clamp(b + w2M*r2M + wM*cM + wMS*cM*cS + wC*cM*cC*(1-cS), 0, 1)
V2 = clamp(b + wM*cM + w2M*r2M + w3M*r3M + w4M*r4M
             + wS*cM*cS + wC*cM*cC, 0, 1)
```

The reported V2 coefficients are `wM=0`, `w2M=0.4121`, `w3M=0.2582`,
`w4M=0`, and `wS=wC=0.2308`. Within this formula, increasing `cS` at fixed
other inputs cannot reduce the score: its pre-clamp slope is `wS*cM >= 0`.
Clamping preserves nondecreasing order. This is a property of the stated
formula, not an empirical test of the missing original implementation.

An additional multiplier `max(eta, cM)` applies when Must requirements exist.
The fitted intercept `b` is zero. The floor `eta` is unavailable and stays blank. It cannot change the full-Must branch because cM equals one there. S1 describes the single-priority branch and the symbolic neutral value for a dimension without requirements. Recreating every boundary case would require the original implementation conventions.

## Collaboration scale and unchanged rules
The cutoffs 0.2, 0.4, 0.6 and 0.8 belong to the higher bin. The final interval includes 1. A pair with zero shared projects (0.30) and one with one shared project (0.25) both have centroid 0.3 before compression.

The global AC transformation maps ordinal centroids
`(0.1, 0.3, 0.5, 0.7, 0.9)` to `(0.3, 0.4, 0.5, 0.6, 0.7)`.
It preserves order and the center, and halves every pairwise score distance.
The original no-history score 0.3 maps to 0.4. Alpha 0.5 was a global
sensitivity variant, not a value estimated from the first validation choices;
it does not imply identical AT and AC distributions.

The technical aggregation remains `AT = (3*DA + ED + 5*LP) / 9`.
The final aggregation remains `AE = (5*min(AT, AC) + max(AT, AC)) / 6`,
using the AC scale of the selected knowledge version. Full Must coverage
remains a hard feasibility condition. A high soft score cannot compensate
for an infeasible team.

The operational collaboration graph is derived from shared-project count
and the expert transformation of that count. OSF and SLF are not operational
graph inputs; see [`SEMANTIC_TRACEABILITY.md`](SEMANTIC_TRACEABILITY.md).

## Follow-up elicitation does not silently redefine V2

The [expert follow-up](EXPERT_FOLLOWUP.md) supports the rationale for a cautious
Low default, while leaving the exact saturation peak and the treatment of
extensively collaborating pairs open for further validation. These responses
do not specify an implemented replacement function. In particular, a proposed
history-specific floor is not part of the V2 results released here.

The no-history value 0.3 is Low, not neutral; the neutral point is 0.5.
Its V2 transformed value is 0.4. Raw saturation outputs, ordinal-state values,
and compressed V2 scores should not be compared without their transformation
and version context. A future change to these rules requires a new knowledge
version and corresponding validation of every affected evaluator and optimizer.
