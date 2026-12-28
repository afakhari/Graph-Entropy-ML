# Graph Entropy for Active Node Labeling

**Amirali Fakhari — Iran University of Science and Technology**  
Academic supervisor: Dr. Alaeian

[Persian documentation](README_FA.md) · [Original framework documentation](docs/UPSTREAM.md) · [MIT license](LICENSE)

## Research question

Can graph-aware entropy scores help select informative vertices for labeling under a limited annotation budget? This project extends the active-learning framework of Fuchsgruber et al. (ICML 2024) with two graph-aware acquisition scores and a CPU-oriented experimental workflow.

## Methods

| Strategy | Selection score |
| --- | --- |
| Random | Random selection from the available pool |
| Least confidence | Predictive uncertainty using the existing aleatoric_propagated configuration with a single GCN |
| Predictive entropy | Shannon entropy of predicted class probabilities |
| Local graph entropy | Equal-weight average of node entropy and mean one-hop neighbor entropy |
| Graph entropy variation | Signed difference H(G) - H(G-v), using degree-normalized Shannon entropy |

For the structural scores, the graph is treated as simple and undirected. Self-loops and duplicate edges are removed. Hypothetical deletion does not modify the training graph. Isolated nodes use their own entropy in the local score. The fixed local weight of 0.5 is not claimed to be optimal.

## Reproduce the experiments (Windows, CPU)

Use 64-bit Python 3.11. MSVC C++ Build Tools may be required.

```bat
install.bat
run.bat
run.bat full
```

The first run uses seed 42 and five acquisition steps. The full run uses seeds 42, 43 and 44 and twenty acquisition steps. Both use CoraML, GCN, one split and initialization per seed, at most 100 epochs and one new node per step. Initial labels are balanced using one known label per class; this is an experimental assumption. Subsequent acquisition is restricted to the training pool.

Run the numerical scoring tests independently:

```bat
.venv\Scripts\python.exe test_entropy_scores.py
```

## Outputs

Each run writes to a unique directory under `results_entropy/`. The exporter produces CSV metrics, acquired node IDs, class distributions, per-step summaries, final metrics, normalized acquisition-curve AUC and available plots. See [results documentation](results/README.md). Only load trusted local PyTorch artifacts.

This repository currently documents the GCN workflow implemented by its runner. No Random Forest experiment or quantitative superiority claim is established by the tracked files alone.

## Code map

- `graph_al/acquisition/entropy_scores.py`: graph-aware scoring functions.
- `config/acquisition_strategy/`: acquisition configurations.
- `test_entropy_scores.py`: numerical tests against explicit deletion and edge cases.
- `run.bat`, `install.bat`: CPU experiment and installation scripts.
- `export_results.py`: metrics and plot export.
- `graph_al/`, `config/`: inherited framework and integration code.

## Attribution and references

This is an academic extension, not the official implementation of the upstream paper. The original framework, its copyright and MIT license are retained.

1. Fuchsgruber et al., [Uncertainty for Active Learning on Graphs](https://arxiv.org/abs/2405.01462), ICML 2024. [Upstream repository](https://github.com/dfuchsgruber/uq-for-al-on-graphs).
2. [Toward Optimal Disease Surveillance with Graph-Based Active Learning](https://pmc.ncbi.nlm.nih.gov/articles/PMC11670094/) — inspiration for local entropy.
3. [Node Importance Ranking of Complex Networks with Entropy Variation](https://www.mdpi.com/1099-4300/19/7/303) — inspiration for structural entropy variation.
4. [Active Learning for Graph Embedding](https://arxiv.org/abs/1705.05085) — related work.

The local score is a simplified one-hop adaptation, not a complete reproduction of the referenced method. The structural score uses degree entropy, not hierarchical or von Neumann entropy.
