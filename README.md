# Graph Entropy in Machine Learning and Active Node Selection

**Amirali Fakhari — Iran University of Science and Technology**  
Instructor: Dr. Alaeian

[Persian guide](README_FA.md) · [Research article (E36)](paper/README.md) · [Core results](research_evidence/CORE_RESULTS.md) · [Reproduction guide](docs/research/RUN_FOUNDATION_FA.md)

## Research scope

This empirical study investigates two related questions: whether graph entropy features improve prediction of structural graph properties, and whether graph-aware acquisition scores improve active node labeling under a fixed label budget.

- **Graph regression:** 10,000 synthetic connected simple graphs from six families; Random Forest prediction of diameter and adjacency spectral radius, with paired entropy feature ablations and classical baselines. Density is computed exactly.
- **Graph neural networks:** plain GCN and entropy-augmented GCN on a common 600-graph subset (384/96/120 train/validation/test), one seed; matched RF comparator.
- **Active learning:** 39 matched GCN runs on Cora-ML and CiteSeer, three seeds, 20 single-node acquisitions per run. Includes structural entropy, community coverage and their combination, alongside dataset-specific baselines.

## Research contributions

The contribution of this course project is an empirical investigation of graph entropy, not a new general-purpose graph learning framework. The project-specific work comprises:

- Construction and validation of a 10,000-graph synthetic corpus across six graph families; paired Random Forest feature ablations for diameter and adjacency spectral radius, with classical numerical baselines.
- Implementation and numerical verification of fixed-partition structural entropy and vertex-level attribution, plus a controlled experiment on label placement and topology.
- Comparison of community coverage, structural entropy and their combination under matched active-learning budgets on Cora-ML and CiteSeer, including 39 audited runs.
- A matched comparison of plain and entropy-augmented graph-level GCNs, with recorded predictions, split identifiers and a Random Forest comparator.
- Reproducible result exports, integrity manifests, and an English research article documenting methods, positive and negative findings, and limitations.

The active-learning infrastructure extends the published ICML 2024 framework by Fuchsgruber et al.; the graph-level GCN adapts the ECHO reference example. The study's contributions are the extensions, experimental design and analysis rather than authorship of those frameworks. Component-level provenance and licenses are documented in [NOTICE.md](NOTICE.md).

## Measured findings

| Comparison | Result |
| --- | --- |
| RF with normalized entropy features vs baseline | MAE reduction 5.81–9.25% in four exploratory comparisons |
| Entropy-augmented GCN vs plain GCN | Diameter MAE 4.777 → 4.023; spectral MAE 1.643 → 1.673 |
| Structural coverage vs structural entropy | Macro-F1 AULC improves on both citation datasets |
| Structural coverage vs random | 58.78 vs 60.61% on Cora-ML; 63.29 vs 62.94% on CiteSeer |

These results do not establish universal superiority or statistical significance. The active-learning protocol assumes a balanced initial labeled pool and a separate labeled validation set. The RF study is exploratory; the graph-level GNN comparison uses one seed. See the [complete results and qualifications](research_evidence/CORE_RESULTS.md) and article.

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

To compile the article from `paper/`, run:

```sh
latexmk -lualatex -interaction=nonstopmode -halt-on-error main.tex
```

## Attribution and licensing

Component-level attribution, project-specific contributions and license information are recorded in [NOTICE.md](NOTICE.md). The original [LICENSE](LICENSE) and [upstream documentation](docs/UPSTREAM.md) are preserved. Dataset redistribution requires separate permission where applicable.

## Instructor revision (new experiments; results pending)

See [the five-seed CPU protocol](docs/research/REVISION_PROTOCOL.md). Historical results above are preserved, not mixed with the new 300-epoch protocol. Run `python run_revision.py --profile core --dry-run` before starting. The six-arm comparison includes degree-matched controls and genuine entropy-free community coverage. Extended arms are exploratory.
On Windows, `run_overnight.bat core` performs unit checks, a short real smoke test, then the 60 core runs. Use `run_overnight.bat all` for the core followed by exploratory arms (150 runs total). The optional paired 200-epoch graph-regression study is `python run_gnn_revision.py`. No new measured results are claimed.
