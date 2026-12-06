# KESO — Expert Systems supplementary material

Supplement for **Knowledge Engineering for Search and Optimization: From Expert Knowledge to Executable and Revisable Models**. Expert Systems submission edition **1.0.0**. This label describes the target venue, not acceptance or publication.

KESO connects decision scoping, semantic elicitation, problem formalization, executable representations, and search with recurrent validation. It distinguishes the expert-informed optimization problem, its evaluators or solver-ready formulations, and the algorithms that solve it. A Bayesian network, surrogate, GA, or MILP solver is an implementation option, not a mandatory component of KESO.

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
| Policy refinement and revalidation | V1–V2 | S2 | `data/v2/refinement_summary.csv`, `data/v2/practitioner_revalidation_summary.csv`, `docs/PRACTITIONER_REVALIDATION.md` |
| Aggregation sensitivity | V2 | S2 | `data/v2/evaluator_sensitivity/`, `scripts/analyze_evaluator_sensitivity.py` |
| BN–surrogate fidelity and candidate choices | V1 only | S2 | `data/surrogate/`, `scripts/analyze_decision_fidelity.py` |
| Equal-call evaluation runtime | V1 only | S2 | `data/surrogate/runtime_raw.csv`, `scripts/verify_package.py` (recomputes and checks condition summaries) |
| Controlled four-person, 510-candidate benchmark | V2 | S2 | `data/v2/optimization_summary.csv`, `data/v2/runtime_summary.csv` (aggregates) |
| Larger teams / 510 candidates and four-person / 1,000 candidates | V2 | S2 | `data/v2/scalability_b0/`, `data/v2/scalability_b1/`, `scripts/analyze_v2_scalability.py` |
| Corrected own-objective baseline selection | V2 | S2, S3 | Commit-pinned workbook in `docs/EXTERNAL_ARTIFACTS.md` |

The historical `data/rq3_exact_vs_ga/` and `data/scalability_b0/` directories contain **V1** evidence retained for lineage. They are not the article's V2 results. The old `keeo_traceability` directory name is retained only for script compatibility.

## Reproduce the released analyses

Python 3 with the standard library is sufficient for the verification and result-analysis scripts below. Run from the repository root, without Python's `-O` option:

```bash
python scripts/verify_package.py
python scripts/analyze_decision_fidelity.py
python scripts/analyze_evaluator_sensitivity.py
python scripts/analyze_v2_scalability.py
```

The verifier should report `All replication-package checks passed.` See each script's `--help` and [reproduction documentation](docs/REPRODUCIBILITY.md) for output locations. The benchmark runners require external evaluator/solver implementations and organizational inputs; they are not self-contained experiment reruns.

The optional command below regenerates the **historical V1** size-four ILP/GA comparison; it does not produce the article's V2 results:

```bash
python scripts/regenerate_tables.py --ilp data/rq3_exact_vs_ga/ilp.csv --ga-runs data/rq3_exact_vs_ga/ga_runs.csv --dataset-label V1_B0_k4 --output-dir reproduced/v1_baseline
```

To compile the supplement, use a standard LaTeX distribution with PDFLaTeX and BibTeX on `supplement/supplement.tex`. The package also includes its compiled PDF.

## What can and cannot be reproduced

This is an **analysis-reproduction package**. It supports recomputation from released candidate-score pairs, runtime records, sensitivity inputs, and V2 configuration summaries. It does not provide unrestricted personnel profiles, original elicitation records, the complete version-matched optimization pipeline, individual V2 scalability GA runs, or the staffing-LLM prompt and raw responses. Practitioner judgments and several calibration/baseline results are reported aggregates, not row-level releases. Detailed boundaries appear in Supplement S3 and `docs/REPRODUCIBILITY.md`.

Optimality comparisons distinguish certified optima from time-limited feasible incumbents. Signed differences are preserved. A GA best-of-30 result is a selection statistic, with all 30 runs included in its reported computational budget. V1 approximation results do not validate V2. Neither model scores nor expert preference counts establish actual project outcomes.

## Provenance and versioning

This is a separate distribution for the Expert Systems article. Public numerical artifacts and scripts are inherited unchanged from [the previous KESO package](https://github.com/isevirtus/keeo-stfp-replication-package/tree/2d36763a432700490873682f23c4d247e17507d1), release 1.3.1, commit `2d36763a432700490873682f23c4d247e17507d1`. The new edition adds a standalone supplement and reorganizes its entry points; it does not introduce new experiments or turn shared results into independent replications. The [legacy README](docs/LEGACY_PACKAGE_README.md) preserves historical documentation. `MANIFEST.sha256` covers the files distributed in this edition.

See [CITATION.cff](CITATION.cff) for package citation metadata. No article DOI is assigned here. Original data-access and redistribution restrictions remain applicable; no new license is inferred for inherited or externally linked artifacts.
