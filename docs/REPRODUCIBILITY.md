# Reproduction scope and artifact status

This is an **analysis-reproduction package**, not a complete optimization
execution environment. Verification establishes consistency of the released
records and checksums, not independent replication of organizational experiments.

## Article-to-artifact map

| Evidence | Version | Public records | Supported operation |
|---|---|---|---|
| RQ1 semantic traceability | V1 core audit; V2 changes separately documented | Eight-construct audit and counts | Inspect six operational traces and two explicit exclusions |
| RQ1 calibration | V1 and V2 | Six examples, targets and scores | Refit both rules and check strict directions, the tie and mean squared errors |
| RQ1 practitioner revalidation | V2 | 40 blinded responses | Recompute all directions, preference strengths and explicit acceptability by group |
| Section 5.4 | V2 retrospective cases | 12 paired judgments and 720 GA runs | Reproduce own-objective selection, Table 7, 720 totals, weight inequalities and run frequencies |
| RQ1 aggregation sensitivity | Fixed corrected AT and compressed AC; alternative final weights | 960 score records, 726 distinct project-team combinations, 16 projects | Recompute per-record scores/ranks, project Top-5 overlap, five weight comparisons, continuous intervals and a separate AC-scale check |
| RQ2 pointwise fidelity | V1 | Three aggregates | Inspect errors; no raw training/holdout predictions |
| RQ2 decision fidelity | V1 | 1,200 candidate-score pairs and summaries | Recompute rankings, overlap, regret and score error |
| RQ2 runtime | V1 | 100 timings | Recompute condition summaries and ratios |
| Historical V1 exact-reference evidence | V1 lineage | 12 MILP records, 360 GA runs | Regenerate signed project comparisons |
| Earlier team-size analysis | V1 lineage | 84 project summaries | Recompute aggregates; no individual GA runs |
| Expert follow-up | Subsequent elicitation; no new executable version | Non-nominal narrative in EXPERT_FOLLOWUP.md | Inspect policy rationale and unresolved refinement boundaries, not independently validate parameter values |
| RQ3 size-four baseline | V2, B0, k=4 | Reported aggregate | Inspect 12 certificates, nine GA matches and reported gaps |
| RQ3 team-size scalability | V2, B0 | 84 MILP records and 84 GA configuration summaries | Recompute ties, score differences, per-size summaries and times |
| RQ3 candidate-pool scalability | V2, B1 | 12 MILP records and 12 GA configuration summaries | Recompute incumbent comparisons, dispersion and times |

## Versions and denominators

B0 has 510 candidates. The new V2 team-size series uses k=5,6,7,8,9,10,12:
84 configurations, 80 certificates, 65 returned-score matches, 2,520 valid GA
runs. B1 has 1,000 candidates and k=4: 12 configurations, no certificates,
nine matches, two MILP-higher and one GA-higher result, 360 valid GA runs.
The same 12 project contexts recur in both experiments.

The separate B0 k=4 RQ3 baseline is not included in either scalability denominator.
It remains an aggregate: 12 certificates, nine GA matches and 360 valid runs.
The old V2 k=5..10 aggregates are confirmed by their 72 matching configurations
in the new B0 data; do not add them again. The historical V1 B0 series is a
different knowledge version even though its size set matches the new V2 series.
No historical V1 B1 data are included or relabeled.

## Analysis convention

The V2 analysis uses decimal arithmetic on released score precision.
A tie is abs(MILP_AE - GA_best_AE) <= 1e-5 in AE score units. Signed differences
are never truncated. Best-of-30 quality is paired with the sum of the 30 run
durations, not the mean time of one run. GA means, medians and standard
deviations are retained as recorded summary statistics, not re-estimated from
unreleased individual runs. See [V2_SCALABILITY.md](V2_SCALABILITY.md) for
solver bounds, protocol exceptions and interpretive limits.

## Running and verifying

All core commands use only the Python standard library:

```bash
python scripts/verify_package.py
python scripts/check_design.py --check
python scripts/analyze_decision_fidelity.py
python scripts/summarize_v2.py
python scripts/analyze_review.py --check
python scripts/weight_intervals.py
python scripts/analyze_v2_scalability.py
python scripts/analyze_evaluator_sensitivity.py
```

The V2 scalability command writes comparisons and summaries under
`reproduced/v2_scalability/`; the canonical counterparts are released under
`data/v2/scalability_b0/` and `data/v2/scalability_b1/`. The verifier checks
their exact correspondence to recomputation, as well as negative-difference,
tolerance, non-contiguous-size, status and runtime-anomaly regressions.

The summary command renders the separate baseline and scalability strata
under `reproduced/v2/`. It does not pool rounded means. Generated outputs and
caches are excluded from the release manifest.

V1 decision-fidelity scores are released to six decimal places. Recalculation
matches the canonical summaries at reported precision; it does not recover the
probability vectors needed for the Brier score.

## Remaining end-to-end requirements

- Complete, version-matched feature extraction, evaluator, GA and MILP code,
  full-precision parameters and software revisions.
- Full elicitation records and original fitting software. The six-case refit is independently reproducible using the supplied data. See [the source index](EXTERNAL_ARTIFACTS.md).
- Original response forms, display reconstruction and interview context beyond the released second-round crosswalk. All 40 judgments can be analyzed locally.
- Hidden service configuration needed for exact repetition of the staffing-LLM sessions. The archived prompt and responses are linked in [LLM provenance](LLM_PROVENANCE.md).
- Approved B0/B1 input manifests and full graph generation code. The seed and target graph characteristics alone cannot reconstruct the additional profiles and edges.
- Individual V2 GA outputs and seed logs: 2,880 runs in the two scalability
  series, plus 360 in the separate B0 k=4 baseline.
- Original B0 k=4 MILP records; complete branch-level logs for scalability,
  including objective offsets and both bounds on the common AE scale.
- Explanation of B0 P10/k=8 timing and a verified environment lock for each
  experiment, including thread, solver and background-load controls.
- Sanitized preparation records and privacy-compatible inputs or a small
  runnable example if industrial inputs cannot be released.

## Follow-up and reporting boundaries

The expert follow-up is a narrative evidence record, not another GA/MILP run
or an independent-expert validation sample. Original questionnaire responses,
timestamps, consent records, and private source links are not distributed.

The second review preserves project, method origins, raw judgments and direction in [the analysis inputs](../data/v2/paired_review/). The P11 sides have the same composition. The source reports no written reasons. [The protocol](PRACTITIONER_REVALIDATION.md) and [reproduction guide](PAIRED_REVIEW.md) distinguish the full review from the 12 paired cases.

Fixed-candidate evaluator-sensitivity inputs and per-project/weight results
are included with an independent analysis implementation. They reproduce
rescoring from component values, not feature extraction or historical search.
The original experiment script is not included. See
[EVALUATOR_SENSITIVITY.md](EVALUATOR_SENSITIVITY.md) for precision, duplicate
compositions, record-based Top-5 selection, and tie handling. Aggregation-weight
sensitivity does not test the saturation peak, missing-history default, or AC
compression factor. A separate fixed-pool check reverses the recorded AC rescaling while holding the final weights constant.

For the historical GPT-4o-mini-assisted preparation, exact execution dates,
access interface, generation settings, and de-identification of every batch
before external processing are not established. Pseudonymization before later
analyses does not establish those earlier processing conditions. The public
package does not supply missing prompts, configuration records, or privacy
approvals. See [EXPERT_FOLLOWUP.md](EXPERT_FOLLOWUP.md) for the separate scope
of the participant's consent to non-nominal characterization.

The staffing-LLM [provenance record](LLM_PROVENANCE.md) links the released prompt and responses. Commit-pinned companion artifacts are indexed in [EXTERNAL_ARTIFACTS.md](EXTERNAL_ARTIFACTS.md).

The V2 script text received for B1 was truncated. It is not included as a
runnable implementation, and complete-looking B0 excerpts are not substituted
for it. No missing run rows, bounds, inputs, or calibration cases are fabricated.
