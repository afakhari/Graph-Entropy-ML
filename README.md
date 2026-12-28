# Graph Entropy in Machine Learning and Active Node Selection

**Amirali Fakhari — Iran University of Science and Technology**  
Instructor: Dr. Alaeian

[Persian guide](README_FA.md) · [Research article (E36)](paper/README.md) · [Core results](research_evidence/CORE_RESULTS.md) · [Reproduction guide](docs/research/RUN_FOUNDATION_FA.md)

## Research scope

This empirical study investigates two related questions: whether graph entropy features improve prediction of structural graph properties, and whether graph-aware acquisition scores improve active node labeling under a fixed label budget.

- **Graph regression:** 10,000 synthetic connected simple graphs from six families; Random Forest prediction of diameter and adjacency spectral radius, with paired entropy feature ablations and classical baselines. Density is computed exactly.
- **Graph neural networks:** plain GCN and entropy-augmented GCN on a common 600-graph subset (384/96/120 train/validation/test), one seed; matched RF comparator.
- **Active learning:** 39 matched GCN runs on Cora-ML and CiteSeer, three seeds, 20 single-node acquisitions per run. Includes structural entropy, community coverage and their combination, alongside dataset-specific baselines.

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

## Attribution

This is an academic extension of [Uncertainty for Active Learning on Graphs](https://arxiv.org/abs/2405.01462) (Fuchsgruber et al., ICML 2024; [upstream repository](https://github.com/dfuchsgruber/uq-for-al-on-graphs)). The original [MIT license](LICENSE) and [documentation](docs/UPSTREAM.md) are preserved. Other reused components retain their own licenses and notices, including GraphWorld and ECHO. References and methodological distinctions are documented in the article. Raw evidence is maintained in this private repository; redistribution requires checking applicable data and component licenses.
