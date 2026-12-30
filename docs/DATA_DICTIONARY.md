# Data dictionary

## Shared identifiers and scores

| Field | Meaning |
|---|---|
| `projeto` / `project_id` | De-identified project label, P1-P12. |
| `team_size_testado` / `team_size_k` | Required number of selected profiles. |
| `AT` / `ilp_AT` / `ga_best_AT` | Technical adequacy. |
| `AC` / `ilp_AC` / `ga_best_AC` | Collaboration adequacy. |
| `AE` / `ilp_AE` / `ga_best_AE` | Overall adequacy optimized by the GA and MILP. |
| `seed` / `ga_best_seed` | Integer random seed. Released historical V1 exact-reference records use seeds 1-30; V2 scalability summaries preserve best_seed only; full per-run seed records are not released. |
| `tempo_s` / `*_time_s` | Wall-clock elapsed time in seconds. |
| `status` / `ilp_status` | GA execution status or solver status. Only exact `Optimal` certifies the combined MILP result. |
| `mip_gap_pct` | Reported solver diagnostic in percent. It is not the GA optimality gap; V2 branch diagnostics are not global AE gaps (see below). |

## GA configuration fields

| Field | Meaning |
|---|---|
| `population_size` | Number of individuals per generation. |
| `generations` | Maximum number of complete generations after initialization. |
| `elitism_count` | Number of elite individuals retained. |
| `mutation_rate` | Configured mutation probability. |
| `crossover_rate` | Configured crossover probability. |
| `stable_gens` | Early-stopping patience in generations without improvement. |
| `crossover_operator` | Crossover operator identifier. |
| `best_generation` | Generation in which the run-best solution was first observed. |
| `gens_executed` | Number of executed generations. |
| `stop_reason` | Recorded stopping condition. |

## Comparison fields

| Field | Meaning |
|---|---|
| `raw_AE_difference_ILP_minus_GA` | `AE_ILP - AE_GA`; the sign is preserved. |
| `signed_difference_pct` | `100 * (AE_ILP - AE_GA) / AE_ILP`. |
| `absolute_difference_pct` | Absolute value of `signed_difference_pct`. |
| `reported_comparison` | `TIE`, `ILP_REPORTED_HIGHER`, or `GA_REPORTED_HIGHER`. |
| `ilp_optimal_certified` | True only when the complete MILP result has status exactly `Optimal`. |

`GA_REPORTED_HIGHER` must not be interpreted as exceeding the optimum when the MILP result is uncertified.

## Surrogate runtime fields

| Field | Meaning |
|---|---|
| `condition` | One of the four evaluator/search combinations described in the README. |
| `project` | De-identified project label P1-P5. |
| `round` | Consecutive timing round, 1-5. |
| `time_s` | Wall-clock time for exactly 210 evaluator calls. |
| `ms_per_evaluation` | Condition mean divided by 210, expressed in milliseconds. |

## Fidelity fields

| Field | Meaning |
|---|---|
| `brier_score` | Mean squared error between the surrogate and BN probability distributions. |
| `mae_expected_score` | Mean absolute difference between expected adequacy scores. |
| `n` | Number of evaluated scenarios or sampled teams. |
| `missing_teacher_rows` | Teacher evaluations unavailable in the end-to-end set. |

## Decision-level fidelity fields

| Field | Meaning |
|---|---|
| `candidate_id` | Project-local de-identified identifier for one sampled candidate team. It does not encode team membership. |
| `teacher_score` / `surrogate_score` | Expected AE produced by the V1 reference BN and V1 analytical surrogate, rounded to six decimals in the public file. |
| `spearman_rho` | Spearman rank correlation between BN and surrogate scores within one project. |
| `pairwise_order_agreement` | Proportion of non-tied candidate pairs ordered in the same direction by both evaluators. |
| `top10_overlap_rate` / `top20_overlap_rate` | Intersection divided by 10 or 20 for the evaluator-specific highest-ranked candidate sets. |
| `shared_top_candidate` | Whether the BN and surrogate maximal-score sets share at least one candidate. |
| `teacher_regret_surrogate_top` | BN-best score minus the BN score assigned to the surrogate-selected candidate. |

## Semantic traceability fields

| Field | Meaning |
|---|---|
| `semantic_definition` | Whether the controlled elicitation record defines the construct's decision meaning. |
| `five_state_anchors` | Whether VL, L, M, H, and VH are all explicitly anchored. |
| `knowledge_specification_path` | Relation or explicit experimental-only disposition in the knowledge specification; replaces the misleading legacy field name `authoritative_model_path`. |
| `evaluator_path` | Direct operational relation, or `not_operational` for an excluded construct. |
| `trace_status` | `direct` for the six operational constructs; `explicit_non_operational` for OSF and SLF. |
| `residual_boundary` | Construct or operationalization boundary retained by the audit. |

## V2 baseline, refinement, and aggregate fields

Blank numeric fields mean unavailable, never zero. The top-level
`optimization_summary.csv` separates three non-overlapping strata; it does
not pool their means.

| Field | Meaning |
|---|---|
| `knowledge_version` | Policy version, distinct from a software revision. |
| `evidence_level` | `reported_aggregate` for the original B0 k=4 baseline; `instance_summary_recomputed` for the two scalability series. |
| `stratum` | `k4` (B0 baseline), `b0_scalability`, or `b1_scalability`. |
| `candidate_pool_size` | 510 (B0) or 1000 (B1). |
| `unique_projects` | 12 recurring contexts, not independent projects per configuration. |
| `team_sizes` | Explicit semicolon-delimited set; B0 scalability excludes 11. |
| `k_min` / `k_max` | Minimum/maximum, not a claim that every intervening size was tested. |
| `configurations` | Project/team-size combinations within one pool. |
| `ga_runs_per_configuration` | 30 repeated runs used for best-of-30 quality. |
| `ga_runs` / `ga_feasible_runs` | Recorded total and hard-Must-feasible runs. |
| `milp_certified` / `milp_feasible_uncertified` | Optimal combined statuses versus feasible values without a certificate. |
| `ga_matches_returned_milp` | Best-of-30 score matches; not necessarily certified optimum hits. |
| `milp_returned_higher` / `ga_returned_higher` | Counts from the signed AE comparison. |
| `mean_absolute_AE_difference` | Mean absolute difference in AE units, not percent. |
| `mean_relative_gap_pct` / `max_relative_gap_pct` | Gaps to certified optima for the reported B0 k=4 baseline only. |
| `max_relative_gap_project` | De-identified baseline project with greatest reported relative gap. |
| `milp_mean_time_per_project_s` / `ga_mean_time_per_run_s` | Baseline timing aggregates; single-run GA time is not the best-of-30 cost. |
| `original_elicitation_scenarios` / `preference_relations` | Six original examples, 14 strict preferences and one tie. See [the calibration cases](../data/v2/calibration/examples.csv). |
| `satisfied_preference_relations` | 13 for V1 and 14 for V2. |
| `reported_fit_error` | Archived aggregate. The independent six-case mean squared errors reproduce both rounded values. |
| `parameter` / `value` / `status` | Reported coefficient and its precision/availability status. |

## Algorithm names and archived identifiers

The article calls the genetic algorithm that uses the manager's scoring rules the **expert-driven GA** (G). The **uniform GA** (U) combines inputs using simple arithmetic means. V1 and V2 identify scoring-rule versions. The paired comparison in Section 5.4 uses G under V2. Each algorithm selected its recommendation using its own objective. Only then were the recommendations compared on the same V2 scale.

The source identifiers and published output keys remain unchanged so that earlier imports and analysis scripts still work.

| Where to look | Expert-driven GA (G) | Uniform GA (U) |
|---|---|---|
| Workbook sheets | `GA Calibrated Runs`, `GA Calibrated Selected` | `GA Uniform Runs`, `GA Uniform Selected` |
| Selection score in the run sheets | `fitness_search` | `fitness_uniform_raw` |
| Workbook project-summary prefix | `GA_calibrated_refined_` | `GA_uniform_selected_refined_` |
| Review origins in `judgments.csv` | `GA_refined` | `Uniform_GA` |
| Method in `runs.csv` and suffix in Table 7 | `G`, `_G` | `U`, `_U` |
| Selected seed in `pairs.csv` | `calibrated_seed` | `uniform_seed` |

In `summary.json`, `calibrated_runs` describes executions of G and `calibrated_selected_higher` counts pairs in which the selected G team scored higher under V2. In `practitioner_revalidation_summary.csv`, `refined_ga_preferred`, `refined_clear` and `refined_slight` count preferences for G. In P11, `GA_refined_or_Uniform_GA_identical_composition` records that the same roster appeared on both sides. The older V1 benchmark uses `GA_CALIBRADO_CCC` for the expert-driven GA with Convex Combination Crossover. These labels do not identify additional algorithms.

## Second practitioner review and Section 5.4

Files are in `data/v2/paired_review/` unless indicated otherwise. See [the analysis protocol](PAIRED_REVIEW.md).

- `judgments.csv` uses `row_id` for the blinded card, `project_id` for the pseudonymous project and `comparison_type` for the alternative. `team_a_origin` and `team_b_origin` decode the sides, which are ambiguous for the identical P11 control. `raw_response` preserves the recorded answer. `normalized_result` encodes GA or Comparator plus clear or slight, or Equivalent (no meaningful preference). `both_teams_acceptable` flags explicit acceptance of both.
- `../practitioner_revalidation_summary.csv` groups by comparator. Two preference columns count all directions including slight ones. The four final fields separate direction by strength. `equivalent` means no meaningful preference. `both_acceptable` sums these responses and all slight preferences. Only a clear preference omits an explicit judgment about both. `identical_composition_control` counts the P11 control once. `evidence_level` indicates recalculation from responses.
- `runs.csv` is keyed by `project,method,seed`. G denotes the expert-driven GA and U the uniform GA. `roster_code` identifies equal compositions within a project. Labels are local to this dataset. `size` and `must_ok` preserve size and the recorded coverage check. `own_score` is the selection objective. AT, AC and AE give V2 technology coverage, collaboration and total. `selected_in_source` marks the archived representative, verified against fresh selection.
- `pairs.csv` links each comparison between the two GAs to the selected seeds, component and total scores. `delta_min` and `delta_max` subtract U from G for the lower and higher components. `weight_tie_ge_1` is blank without an isolated tie at w ≥ 1. Order codes +1, 0 and −1 denote G above, tied with and below U. Run counts compare each G run with selected U. The last three fields identify the highest V2 value among all U runs, its seed and whether it exceeds selected G. This extra run is never substituted for the displayed U team.
- `table7.csv` formats the four illustrative pairs. `summary.json` gives directional bounds, accepted-comparison totals, run counts with and without the control, and projects with a feasible counterexample.
- The separate `evaluator_sensitivity/` outputs `intervals.csv`, `boundary_teams.csv`, `grid_check.csv` and `collaboration_scale.csv` are described in [the sensitivity guide](EVALUATOR_SENSITIVITY.md).

## V2 scalability input summaries

Each `data/v2/scalability_b0/` or `scalability_b1/` folder contains:

- `ilp_results.csv`: one returned MILP result per project/team-size.
- `ga_summary.csv`: one recorded 30-run GA summary per project/team-size.
- `comparison.csv`: joined, recomputed score comparison and diagnostics.
- `summary.csv`: overall pool/experiment aggregate.
- `team_size_summary.csv` (B0 only): the same measures for each tested k.

| Input field | Meaning |
|---|---|
| `project`, `team_size_tested` | Project P1–P12 and tested team size; together form the within-pool key. |
| `metodo` | Original method label (ILP); the paper uses MILP for the mathematical formulation. |
| `status` | Combined solver status with branch outcomes where applicable. |
| `AT`, `AC_original`, `AC_after_compression`, `AE` | MILP solution's technical, original collaboration, V2 collaboration, and final scores. |
| `time_s` | MILP invocation duration, including both branches. |
| `mip_gap_pct`, `best_bound` | Literal internal branch diagnostics, **not global AE gap/bound**. Do not compare best_bound directly to final AE. |
| `must_dom_ok`, `must_eco_ok`, `must_ling_ok`, `all_must_ok` | Recorded hard-requirement checks by technical dimension and jointly. |
| `ilp_suffered` | Source diagnostic flag; preserved, not used as a certification criterion. |
| `n_runs`, `n_valid_runs`, `valid_rate` | Recorded GA run and feasibility counts/rate. |
| `best_AE`, `best_AT`, `best_AC` | Best GA solution's scores; AC uses the V2 compressed scale. |
| `best_seed`, `best_time_s`, `stop_reason_best` | Recorded best run's seed, duration, and stopping reason. |
| `AE_mean`, `AE_median`, `AE_std` | Recorded within-configuration GA score summaries; SD is not recomputed from raw runs. |
| `AT_mean`, `AC_mean` | Recorded run-mean component scores. |
| `time_total_s`, `time_mean_s`, `time_median_s` | Sum, mean and median of 30 GA run durations; no time SD is supplied. |

## V2 derived comparison and summary fields

| Derived field | Meaning |
|---|---|
| `pool`, `candidate_pool_size`, `team_size_k`, `knowledge_version` | Explicit experiment/version keys. |
| `milp_status`, `milp_certified` | Original status and 1 only for exact Optimal. |
| `milp_AE`, `ga_best_AE` | Score pair at released precision. |
| `signed_AE_difference` | MILP minus GA; negative values are preserved. |
| `absolute_AE_difference` | Absolute score difference. |
| `signed_relative_difference_pct` | 100 times signed difference divided by returned MILP AE; not an optimality gap for uncertified results. |
| `comparison` | TIE if absolute difference <=1e-5; otherwise MILP_HIGHER or GA_HIGHER. |
| `ga_AE_mean`, `ga_AE_median`, `ga_AE_std` | Recorded within-configuration GA summaries. |
| `ga_runs`, `ga_valid_runs` | Configuration counts. |
| `milp_time_s`, `ga_mean_time_s`, `ga_total_time_s` | MILP invocation, mean GA run, and all 30 GA run durations in seconds. |
| `runtime_review_required` | 1 for B0 P10/k=8, the material nominal-budget exception; not an automatic exclusion. |
| `milp_time_mean_s`, `milp_time_median_s` | Across-configuration MILP duration summaries. |
| `ga_time_mean_per_run_s`, `ga_time_mean_30_runs_s` | Mean per-configuration GA run mean and 30-run total. |
| `ga_mean_AE_across_instances` | Mean of recorded within-configuration score means, not a measure of task effectiveness. |
| `ga_within_instance_std_median/min/max` | Summary of recorded GA score SDs, not a pooled SD. |
| `mean_signed_relative_difference_pct` | Signed relative differences averaged without truncation. |
| `max_absolute_AE_difference` | Largest observed absolute difference within the stratum. |

See [V2_SCALABILITY.md](V2_SCALABILITY.md) for precision, bounds and protocol
exceptions; [REPRODUCIBILITY.md](REPRODUCIBILITY.md) for the artifact boundary.

## De-identification

Selected-team IDs and project descriptions were removed before publication.

## Fixed-candidate evaluator sensitivity

Files under `data/v2/evaluator_sensitivity/` refer to a separate 16-project
corpus, not the 12-project exact/scalability instances.

| Field | Meaning |
|---|---|
| sample_id | Unique project/generator/seed key for one historical run-result record. |
| project | P1–P16 within this corpus; not a cross-experiment join key. |
| generator | GA_before or GA_corrected; candidate origin, not the scoring version used here. |
| seed | Recorded integer 1–30 in each project/generator group. |
| candidate_id | Opaque project-specific composition identifier; repeats identify equal membership sets without releasing membership. |
| team_size | Number of members, four to nine. |
| AT_final, AC_final | Corrected technical and compressed collaboration component scores, held fixed. |
| AE_recorded_v2 | Recorded overall V2 score used to check 5:1 recomputation. |
| AE_mean, AE_mixminmax_w5 | Simple-mean and 5:1 scores of the same record. |
| diferenca_media_menos_mixminmax | Mean minus 5:1 score, the imbalance penalty. |
| rank_mean_in_project, rank_mixminmax_in_project | Descending within-project ranks; exact ties get average ranks. |
| top5_mean, top5_mixminmax | True for one of exactly five selected records; input order breaks exact ties. |
| top5_overlap_count/rate | Intersection of two five-record sets and intersection divided by five. |
| weight_min, weight_max | Weights applied to the lower and higher component, respectively. |
| top1_same_projects/rate | Projects retaining the 5:1 selected record, and count divided by 16. |

Scope, numerical extraction, summary metrics, and reproducibility boundaries
are specified in [EVALUATOR_SENSITIVITY.md](EVALUATOR_SENSITIVITY.md).

## Calibration and linked checks

`data/v2/calibration/examples.csv` stores the original six examples in rank order. The folder groups both versions because V2 reused the V1 examples. `case` is a local label. `must_count`, `should_count` and `could_count` count the developers covering each technology. `rank` is the retained rank label and `target` is the researchers' numerical encoding. `v1_recorded` and `v2_recorded` are the archived scores. See [knowledge versions](KNOWLEDGE_VERSIONS.md) for the two feature maps.

`design_checks.json` records the refits, predictions, errors, strict agreements and reproduced ties. `reviewed_pairs` covers the direction of each GA comparison and the P7 cards. `interval_evidence` lists weight-5 leaders, leaders retained at both endpoints and rival witnesses. `changed` lists projects without a retained leader. `k8_seconds` contains matched means in seconds with and without P10. See `scripts/check_design.py` to regenerate the results.
