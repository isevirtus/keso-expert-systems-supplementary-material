# Section 5.4 · Diagnosing disagreements on the same recommendations

The **expert-driven GA** (G) searches for teams using an objective function shaped by the staffing manager's judgments. The **uniform GA** (U) uses simple arithmetic means. This analysis traces both recommendations from each comparison back to the runs that produced them. See the [mapping to the archived identifiers](DATA_DICTIONARY.md#algorithm-names-and-archived-identifiers).

## Offline reproduction

Run `python scripts/analyze_review.py --check` from the repository root with Python 3.10+. Only [judgments.csv](../data/v2/paired_review/judgments.csv) and [runs.csv](../data/v2/paired_review/runs.csv) are analysis inputs. The script derives each choice from the raw answer and the two origins, cross-checks the published labels, selects teams and rebuilds all four result files under `reproduced/review/`. A mismatch returns a nonzero exit code. The reference files are never overwritten. `python scripts/verify_package.py` also runs this check and verifies the manifest.

| File | Unit and purpose |
|---|---|
| [practitioner_revalidation_summary.csv](../data/v2/practitioner_revalidation_summary.csv) | Three comparator groups derived from 40 answers |
| [pairs.csv](../data/v2/paired_review/pairs.csv) | One row per GA comparison, including the P11 control and the selected seeds |
| [table7.csv](../data/v2/paired_review/table7.csv) | Four illustrative comparisons with scores rounded to five decimals |
| [summary.json](../data/v2/paired_review/summary.json) | Directional tests, interval, run counts and exclusion checks |

## Optional import from published evidence

Download the raw files linked in [EXTERNAL_ARTIFACTS.md](EXTERNAL_ARTIFACTS.md) in their original formats. Do not resave the workbook or CSV. Run the following commands in a Python environment with `openpyxl==3.1.5`, placing both downloads at the repository root or supplying their paths.

```sh
python scripts/extract_review.py 05_RQ4_Algorithmic_Baselines.xlsx practitioner_second_round_crosswalk.csv
python scripts/analyze_review.py --input-dir reproduced/review-inputs --output-dir reproduced/reimport --check
```

The importer checks both SHA-256 values. It projects the crosswalk onto eight fields. For each project with a comparison between the two GAs it reads the workbook sheets `GA Calibrated Runs` (expert-driven GA) and `GA Uniform Runs` (uniform GA). It checks team size, unique members, recorded Must feasibility, selected seed and membership against the two Selected sheets, and component totals against Per-Project Results. Within each project, the importer assigns roster labels in order of first appearance, processing G before U and sorting each group by seed. No developer identifiers are exported. For the identity of the displayed teams we rely on the authors' [composition matching record](https://github.com/Felipeomc/expert-guided-stfp-seip-2027-supplementary-material/blob/54ba0a31d06156d5a64de6048b454a03c302c786/llm_experiment/traceability/practitioner_evaluation_status.md). The public crosswalk supports a join on project and comparator but omits rosters. The original confidential response form is unnecessary for recalculating the public results.

## Which observations belong together?

- The 40 unique cards compare the expert-driven GA's recommendations with 16 LLM teams, 12 historical teams and 12 teams from the uniform GA. Only the last 12 link both alternatives to GA runs. The 720 rows represent 12 projects × 2 methods × 30 seeds. A composition can recur.
- In this review G used the V2 objective. Within each method select the valid run of highest own score, breaking exact ties by the smallest seed. For U, `fitness_uniform_raw` determines selection. Its V2 scores serve only for subsequent comparisons. G scored higher in 11 of these pairs. P11 was identical. The full 16-project baseline includes four more projects and yields 14 higher G scores and two ties.
- The [960-record rescoring exercise](EVALUATOR_SENSITIVITY.md) and the [controlled benchmarks](V2_SCALABILITY.md) serve different purposes. The latter measure agreement with certified optima using separate problem instances. Neither supplies the 720-row denominator.

## Three checks with different implications

1. **Implementation.** For technology coverage AT and prior collaboration AC, let m be their minimum and M their maximum. The V2 score is F(w) = (w m + M)/(w + 1) at w = 5. Every recorded total agrees within absolute tolerance 1e-12. This checks the final aggregation given the components. It cannot validate the extraction or calculation of the components themselves.
2. **Model.** Hold the selected teams fixed. For a preference for G, require w(m_G − m_U) + M_G − M_U > 0. Reverse the inequality for a preference for U. Both slight and clear preferences specify direction. Leave the six no-preference answers unconstrained. Solve the inequalities for w ≥ 1 using exact fractions of archived decimal inputs. At w = 5 four of six directions agree. At w = 1 three agree. P5 requires w below about 1.78750, P9 above 1.61778 and P15 above 1.35561. The open interval (1.61778, 1.78750), with rounded bounds, therefore accommodates five. No weight in this family accommodates P7 because G scores higher on both criteria and the manager preferred U. Table 7 shows these three order reversals and P7. The interval diagnoses sensitivity. It is neither a fitted replacement policy nor evidence of what motivated the manager.
3. **Search.** Compare each G run against one known feasible alternative, the selected U team, on the same V2 scale. Counts below that score use a tolerance of 1e-12. There are 94/360 in eight projects, including 12/30 in P5 and 11/30 in P7. Excluding P11 leaves 67/330 in seven of eleven projects. This comparison uses unequal search budgets. It cannot estimate which algorithm performs better under equal budgets. In P2, the manager saw the uniform GA's selection from seed 2 (0.445913). A different feasible run of the uniform GA, seed 27 (0.472861), exceeded the best score achieved by the expert-driven GA (0.471248). This counterexample establishes that the latter was suboptimal. The manager never evaluated the extra run in this comparison.

The [review protocol](PRACTITIONER_REVALIDATION.md) describes the separate 9/11 LLM exclusion check. The project list comes from the recorded display audit. The released projection cannot reconstruct the display from the organization's graph.

## Reusing judgments after a proposed change

Run `python scripts/check_design.py --check`. Four of the six directional judgments agree at w=5. The remaining six cards express no preference, including P11 where the teams are identical. For P7 the manager clearly preferred the uniform GA, historical team and language model proposal on cards R005, R010 and R023. These are three of the six clear preferences for a comparator among all 40 cards. They share a focal recommendation. The cards cannot explain the manager's reason.

For every weight strictly between the P9 and P5 bounds (approximately 1.61778 and 1.78750), five directional preferences agree. The script tests these bounds on the separate fixed-candidate archive. Once multiplied by the positive denominator w+1, each score difference is affine. For each original leader lost in P1, P5, P9 and P15, the script identifies one rival that beats it at both bounds. In each remaining project, at least one original leader remains a winner at both bounds. This proves the result throughout the interval, using a tie tolerance of 1e-12. The [archived checks](../data/v2/calibration/design_checks.json) record the witnesses. The result concerns rescoring existing candidates, without rerunning a GA.
