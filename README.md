# Graph Entropy in Machine Learning and Active Node Selection

**Amirali Fakhari — Iran University of Science and Technology**  
Instructor: Dr. Alaeian

[Persian guide](README_FA.md) · [Final submission article](paper/submission.tex) · [Persian defense presentation](presentation/README.md) · [Current five-seed results](research_evidence/revision_2026_12_30/README.md) · [Historical results](research_evidence/CORE_RESULTS.md) · [Reproduction guide](docs/research/RUN_FOUNDATION_FA.md)

## Research scope

This empirical study investigates two related questions: whether graph entropy features improve prediction of structural graph properties, and whether graph-aware acquisition scores improve active node labeling under a fixed label budget.

- **Graph regression:** 10,000 synthetic connected simple graphs from six families; Random Forest prediction of diameter and adjacency spectral radius, with paired entropy feature ablations and classical baselines. Density is computed exactly.
- **Graph neural networks:** plain GCN and entropy-augmented GCN on a common 600-graph subset (384/96/120 train/validation/test), five paired seeds, 200 epochs; matched RF comparator.
- **Active learning:** 150 matched GCN runs on Cora-ML and CiteSeer, five seeds, 20 single-node acquisitions per run. Includes structural entropy, community coverage and their combination, alongside dataset-specific baselines.

## Research contributions

The contribution of this course project is an empirical investigation of graph entropy, not a new general-purpose graph learning framework. The project-specific work comprises:

- Construction and validation of a 10,000-graph synthetic corpus across six graph families; paired Random Forest feature ablations for diameter and adjacency spectral radius, with classical numerical baselines.
- Implementation and numerical verification of fixed-partition structural entropy and vertex-level attribution, plus a controlled experiment on label placement and topology.
- Comparison of community coverage, structural entropy and their combination under matched active-learning budgets on Cora-ML and CiteSeer, including 150 audited runs and degree controls.
- A matched comparison of plain and entropy-augmented graph-level GCNs, with recorded predictions, split identifiers and a Random Forest comparator.
- Reproducible result exports, integrity manifests, and an English research article documenting methods, positive and negative findings, and limitations.

The active-learning infrastructure extends the published ICML 2024 framework by Fuchsgruber et al.; the graph-level GCN adapts the ECHO reference example. The study's contributions are the extensions, experimental design and analysis rather than authorship of those frameworks. Component-level provenance and licenses are documented in [NOTICE.md](NOTICE.md).

## Measured findings (current revision)

| Comparison | Result |
|---|---|
| RF with normalized entropy features vs baseline (historical corpus study) | MAE reduction 5.81–9.25% in four exploratory comparisons |
| Entropy-augmented GCN vs plain GCN (five paired seeds) | Diameter MAE 2.179 → 1.661; spectral radius MAE 0.625 → 0.557 |
| Structural coverage vs community coverage | Macro-F1 AULC +5.94 pp Cora-ML; +0.99 pp CiteSeer |
| Structural coverage vs degree coverage | +0.17 pp Cora-ML; −0.63 pp CiteSeer |
| Hybrid vs random | +6.60 pp Cora-ML; +1.55 pp CiteSeer |
| Timing validation | Three interrupted runs reproduced identically; 360 valid selection measurements |

The evidence supports a conditional benefit of entropy rather than a universal ranking. The primary evaluation, four metrics with sample SD, paired/factorial contrasts, convergence and timing are in the [current evidence report](research_evidence/revision_2026_12_30/README.md). Five seeds and reused graph populations constrain inference. Historical data are separate. The original new ZIPs are retained by the author and identified by SHA-256, not claimed to be uploaded here.

## Repository map

| Path | Purpose |
| --- | --- |
| [paper/](paper/) | Article source, bibliography, measured tables and generated figures |
| [graph_properties/](graph_properties/) | Graph generation, entropy, RF, GNN and validation |
| [graph_al/](graph_al/) | Active-learning framework and acquisition integration |
| [config/](config/) | Experiment configurations |
| [research_evidence/](research_evidence/) | Archived results, audit tables and integrity manifest |
| [third_party/](third_party/) | Third-party code and attribution |
| [docs/](docs/) | Research protocols, reproduction guides and upstream documentation |
| [presentation/](presentation/) | Presentation source materials |

## Reproduce or inspect

No retraining is required to inspect recorded results. The main branch contains the research source and evidence; the original research branch remains preserved.

Windows CPU setup: Python 3.11 (64-bit), then `install.bat` (MSVC Build Tools may be needed). Existing compatible environments can be reused.

```bat
.venv\Scripts\python.exe import_evidence.py
.venv\Scripts\python.exe -m unittest graph_properties.test_foundation
.venv\Scripts\python.exe test_entropy_scores.py
.venv\Scripts\python.exe run_matched_local.py --dry-run
```

See the [CPU guide](docs/research/RUN_FOUNDATION_FA.md) for graph regression. The matched runner supports explicit datasets, seeds and methods; choose the historical dataset-specific strategy set when reproducing archived experiments. The legacy `run.bat` is a separate five-method experiment, not the complete matched benchmark.

To compile the final submission article from `paper/`, run:

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error submission.tex
```

## Attribution and licensing

Component-level attribution, project-specific contributions and license information are recorded in [NOTICE.md](NOTICE.md). The original [LICENSE](LICENSE) and [upstream documentation](docs/UPSTREAM.md) are preserved. Dataset redistribution requires separate permission where applicable.

## Instructor revision (completed)

[Five-seed protocol](docs/research/REVISION_PROTOCOL.md) · [Timing follow-up](docs/research/TIMING_REVISION.md) · [Persian response to instructor](docs/research/INSTRUCTOR_RESPONSE_FA.md).

The recorded study is complete; no retraining is needed to inspect the tables. For prospective reproduction only, use run_overnight.bat all, run_gnn_revision.py and run_timing_revision.bat. Preserve existing result directories and source commits; the original run manifests pin those versions.
