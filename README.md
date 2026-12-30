# KESO supplementary material for Expert Systems with Applications

**Knowledge Engineering for Search and Optimization: Tracing Expert Judgments from Objectives to Recommendations**

ESWA submission edition 2.1.0. This edition accompanies a manuscript under preparation.

## From expert judgments to checks on recommendations

The design question concerns how to build an optimization model with experts and reuse their judgments when reviewing its rules, implementation and recommendations. The three empirical questions examine different parts of that process. Read [the supplement](supplement/supplement.pdf) for the six calibration cases in S1 and the evaluation in S2.

Run `python scripts/check_design.py --check` to verify the following results offline. Without `--check` the script prints [all derived checks](data/v2/calibration/design_checks.json). Use Python 3.10 or later from this directory.

- **RQ1.** Refit both coverage rules on the [same six examples](data/v2/calibration/examples.csv). V1 and V2 reproduce 13 and 14 of 14 strict preferences. Neither reproduces the tie. The mean squared error on the encoded ranks increases. On the separate GA comparisons, V2 agrees with four of six directional preferences. The other six responses give no direction. The 31 of 40 count refers to both teams being acceptable across all comparator groups.
- **RQ2.** The [V1 fidelity and runtime records](data/surrogate/) compare an arithmetic approximation with a Bayesian network. The commands below cover these separate analyses.
- **RQ3.** The V2 runtime comparison for teams of eight retains P10. Omitting that case from both methods reverses the comparison of means. The available records do not explain the solver overrun.
- **Design synthesis.** The weights fitting five preferences change the leader in P1, P5, P9 and P15 throughout the open interval in [the paired analysis](docs/PAIRED_REVIEW.md). This check rescores archived candidates. It does not predict what a new search would return.

## Reproduce Section 5.4 and Table 7

How can engineers tell whether to revisit the scoring rule, ask the manager for more information, or investigate the search? We connected the manager's recorded choices to the scores and runs behind the two GA recommendations for each of 12 projects.

The **expert-driven GA** (G) is the genetic algorithm whose objective function reflects the staffing manager's judgments about technology coverage and prior collaboration. The **uniform GA** (U) uses simple arithmetic means. Each algorithm selects a team using its own objective. We then compare both teams under the V2 scoring rules. The [data dictionary](docs/DATA_DICTIONARY.md#algorithm-names-and-archived-identifiers) connects these names to the original workbook and script identifiers.

Run the following from the repository root with Python 3.10 or newer. The analysis uses the standard library and works offline.

```sh
python scripts/analyze_review.py --check
```

- [40 blinded judgments](data/v2/paired_review/judgments.csv) give [the direction and strength of preferences](data/v2/practitioner_revalidation_summary.csv) for all three comparators. Both teams were explicitly acceptable on 31 cards.
- [720 run records](data/v2/paired_review/runs.csv) cover the 12 GA comparisons, with 30 runs per algorithm per project. [The script](scripts/analyze_review.py) repeats selection under each algorithm's own objective and checks the final V2 calculation for every record.
- [All 12 pairs](data/v2/paired_review/pairs.csv), [the four cases in Table 7](data/v2/paired_review/table7.csv) and [the summary](data/v2/paired_review/summary.json) show which disagreements a different weight can explain. Changing the weight can reproduce the manager's preference in P5. In P7 the preferred team trails on both criteria. In 94 of 360 runs the expert-driven GA returned a team with a lower V2 score than the uniform GA's selected team.
- [Analysis guide and optional source import](docs/PAIRED_REVIEW.md) covers denominators, tie rules, control exclusions and limits. [Review protocol](docs/PRACTITIONER_REVALIDATION.md) explains exactly which teams the manager saw.

## Start here

- **[Supplementary PDF](supplement/supplement.pdf)**: S1 model and execution details; S2 complete protocols and detailed results; S3 artifact map and reproduction boundaries.
- **[Supplementary LaTeX source](supplement/supplement.tex)** and [bibliography](supplement/references.bib).
- **[Knowledge versions](docs/KNOWLEDGE_VERSIONS.md)**: V1 is the initial policy, with a BN reference and an optional surrogate. V2 refines coverage and collaboration independently of evaluator technology.
- **[Data dictionary](docs/DATA_DICTIONARY.md)** and **[reproduction scope](docs/REPRODUCIBILITY.md)**.
- **[Pinned external artifacts](docs/EXTERNAL_ARTIFACTS.md)**: corrected baseline workbook, complete MILP formalization, and historical-profile availability. These remain in their authors' repositories at immutable commits.

## Article-to-artifact map

| Article evidence | Policy | Supplement | Released artifacts |
|---|---|---|---|
| Knowledge specification and exclusions | V1–V2 | S1, S2 | `data/keeo_traceability/`, `docs/SEMANTIC_TRACEABILITY.md` |
| Calibration and design checks | V1 and V2 | S1, S2 | `data/v2/calibration/`, `scripts/check_design.py` |
| Policy refinement and revalidation | V1–V2 | S2 | `data/v2/refinement_summary.csv`, `data/v2/practitioner_revalidation_summary.csv`, `docs/PRACTITIONER_REVALIDATION.md` |
| Second review and Section 5.4 | V2 | S2.4 | [Record-level analysis](docs/PAIRED_REVIEW.md), `scripts/analyze_review.py` |
| Aggregation sensitivity | V2 | S2 | `data/v2/evaluator_sensitivity/`, `scripts/analyze_evaluator_sensitivity.py`, `scripts/weight_intervals.py` |
| BN–surrogate fidelity and candidate choices | V1 only | S2 | `data/surrogate/`, `scripts/analyze_decision_fidelity.py` |
| Equal-call evaluation runtime | V1 only | S2 | `data/surrogate/runtime_raw.csv`, `scripts/verify_package.py` (recomputes and checks condition summaries) |
| Controlled four-person, 510-candidate benchmark | V2 | S2 | `data/v2/optimization_summary.csv`, `data/v2/runtime_summary.csv` (aggregates) |
| Larger teams / 510 candidates and four-person / 1,000 candidates | V2 | S2 | `data/v2/scalability_b0/`, `data/v2/scalability_b1/`, `scripts/analyze_v2_scalability.py` |
| Corrected own-objective baseline selection | V2 | S2, S3 | Commit-pinned workbook in `docs/EXTERNAL_ARTIFACTS.md` |

The historical `data/rq3_exact_vs_ga/` and `data/scalability_b0/` directories contain **V1** evidence retained for lineage. They are not the article's V2 results. The old `keeo_traceability` directory name is retained only for script compatibility.

## Reproduce the released analyses

Python 3.10 or newer with the standard library is sufficient for the verification and result-analysis scripts below. Run from the repository root, without Python's `-O` option:

```bash
python scripts/verify_package.py
python scripts/check_design.py --check
python scripts/analyze_decision_fidelity.py
python scripts/analyze_evaluator_sensitivity.py
python scripts/weight_intervals.py
python scripts/analyze_v2_scalability.py
```

The verifier should report `All replication-package checks passed.` See each script's `--help` and [reproduction documentation](docs/REPRODUCIBILITY.md) for output locations. The benchmark runners require external evaluator/solver implementations and organizational inputs; they are not self-contained experiment reruns.

The optional command below regenerates the **historical V1** size-four ILP/GA comparison; it does not produce the article's V2 results:

```bash
python scripts/regenerate_tables.py --ilp data/rq3_exact_vs_ga/ilp.csv --ga-runs data/rq3_exact_vs_ga/ga_runs.csv --dataset-label V1_B0_k4 --output-dir reproduced/v1_baseline
```

To compile the supplement, use a standard LaTeX distribution with PDFLaTeX and BibTeX on `supplement/supplement.tex`. The package also includes its compiled PDF.

## What can and cannot be reproduced

The included scripts recompute published analyses from archived inputs. Full industrial data preparation, the complete historical search pipeline and individual V2 scalability runs remain outside this release. The 12 retrospective GA comparisons, the sensitivity pools and the 12 four-person solver benchmarks answer different questions. Their denominators are separate. See [the reproduction boundaries](docs/REPRODUCIBILITY.md) and [pinned external sources](docs/EXTERNAL_ARTIFACTS.md).

## Provenance and versioning

This edition extends [the earlier supplement](https://github.com/isevirtus/keso-expert-systems-supplementary-material/tree/da2a58d5fab73bf8f8480880df5484390515b5b5) with analyses of existing observations. The original experiments are shared with related work. The new analysis links pre-existing records and does not add participants or search runs. See [the change history](CHANGELOG.md) and [file checksums](MANIFEST.sha256). The [legacy README](docs/LEGACY_PACKAGE_README.md) is retained for historical context only.
