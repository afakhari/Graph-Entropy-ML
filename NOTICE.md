# Research contributions and software provenance

**Course project:** Analysis and Evaluation of Graph Entropy in Structural Property Prediction and Active Node Selection Using Machine Learning and Graph Neural Networks

**Student:** Amirali Fakhari — Iran University of Science and Technology  
**Instructor:** Dr. Alaeian

## Project-specific research

The study investigates entropy features for graph regression and graph-aware active node labeling. Its project-specific contributions include the synthetic graph corpus and evaluation protocols, entropy feature ablations, fixed-partition structural entropy attribution and validation, coverage-based acquisition extensions, matched GCN/RF comparisons, result export and audit tooling, and the research manuscript. These are extensions and empirical comparisons; no claim is made that the underlying entropy definitions, Random Forest, GCN, or reused research frameworks were invented in this project.

See [article](paper/README.md), [results](research_evidence/CORE_RESULTS.md), and [research evidence register](docs/research/RESEARCH_EVIDENCE_REGISTER.md) for precise experimental scope and provenance.

## Reused and adapted software

| Component | Origin and role | License and notice |
| --- | --- | --- |
| Active-learning framework | [Uncertainty for Active Learning on Graphs](https://github.com/dfuchsgruber/uq-for-al-on-graphs), Fuchsgruber et al., ICML 2024 ([paper](https://arxiv.org/abs/2405.01462)). Existing training, data and acquisition infrastructure extended for this study. | [MIT license](LICENSE); [original documentation](docs/UPSTREAM.md). |
| ER graph generator | [GraphWorld](https://github.com/google-research/graphworld); adapted generator in `graph_properties/vendor/er_simulator.py`. | [Apache-2.0](graph_properties/vendor/LICENSE); [adaptation notice](graph_properties/vendor/NOTICE.md). |
| Structural entropy numerical reference | [selib](https://github.com/SuuTTT/selib); vendored reference used for numerical cross-checks, not for claiming a new acquisition method. | [MIT](graph_properties/vendor/selib/LICENSE); [provenance](graph_properties/vendor/selib/NOTICE.md). |
| Graph-level GCN example | [ECHO](https://github.com/Graph-ECHO-Benchmark/ECHO); reference GCN and loader retained under `third_party/echo/`. The project uses its own synthetic graph corpus and matched evaluation. | [MIT](third_party/echo/LICENSE); [provenance](third_party/echo/NOTICE.md). |

All original copyright and permission notices remain intact. This document supplements, rather than replaces, those licenses. The bibliography identifies methodological references; inclusion of source code does not imply reproduction of all published results. Dataset redistribution rights are separate from software licensing, and the archived evidence is retained in the private research repository.

## Implementation entry points

- `graph_properties/benchmark.py`, `entropy_ablation.py`, `gnn_demo.py`: graph-property experiments (including reused components identified above).
- `graph_properties/node_selection.py`, `entropy_audit.py`, `label_experiment.py`: structural attribution, numerical checks and label-placement experiments.
- `graph_al/acquisition/entropy_scores.py` and acquisition integration: entropy-based scoring extensions within the existing active-learning framework.
- `research_evidence/` and `paper/`: recorded measurements and scientific analysis.

The source history and original documentation remain available for verification.
