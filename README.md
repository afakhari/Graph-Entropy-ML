# Graph Entropy in Machine Learning and Active Node Selection

**Amirali Fakhari — Iran University of Science and Technology**  
Instructor: Dr. Alaeian

[راهنمای فارسی](README_FA.md) · [Revised article (PDF)](paper/comprehensive/article.pdf) · [Supplementary results](paper/comprehensive/supplementary.pdf) · [Defense presentation](presentation/README.md) · [Experimental evidence](research_evidence/README.md)

## Start here

| Deliverable | Location |
|---|---|
| Final English article | [Final 31-page PDF](paper/comprehensive/article.pdf), [supplementary results](paper/comprehensive/supplementary.pdf), [LaTeX source](paper/comprehensive/main.tex) and [build instructions](paper/comprehensive/README.md) |
| Persian defense (14 slides, with notes) | [Presentation source and instructions](presentation/README.md) |
| Five-seed results and scientific analysis | [Current results](research_evidence/revision_2026_12_30/README.md) |
| Full-precision seed metrics and learning curves | [Evidence tables](research_evidence/revision_2026_12_30/full_precision/README.md) |
| Extended scientific analysis | [Analysis tables](paper/comprehensive/extended_evidence/) and [reproduction guide](paper/comprehensive/README.md) |
| Instructor's requested revisions | [Persian response](docs/research/INSTRUCTOR_RESPONSE_FA.md) |
| Reproduction and audit | [Documentation](docs/README.md) |

## Research scope

This study evaluates graph entropy as a structural descriptor for graph-property regression and as a vertex score for active node labeling. It uses a corpus of 10,000 synthetic connected graphs, paired regression on a 600-graph subset, and a controlled active-learning experiment on Cora-ML and CiteSeer.

The completed revision comprises 150 classification runs (15 policies × two graphs × five seeds, 20 additional labels per run, 3,150 GCN fits), 10 graph-regression runs, three matching timing reruns, and 360 independent model-free acquisition measurements.

## Main findings

| Comparison | Result |
|---|---|
| Structural coverage vs entropy-free community coverage | Macro-F1 AULC +5.94 pp (Cora-ML), +0.99 pp (CiteSeer) |
| Structural coverage vs degree coverage | +0.17 pp, −0.63 pp |
| Hybrid random/structural coverage vs random | +6.60 pp, +1.55 pp |
| GCN with entropy vs plain GCN | Diameter MAE 2.179 → 1.661; spectral-radius MAE 0.625 → 0.557 |
| Selection timing | First graph preprocessing dominates the measured cost of structural coverage |

Entropy augmentation improves mean diameter prediction in all five paired seeds, while RF retains lower mean error. The node-labeling results show why both degree and community coverage are necessary controls. The evidence does not establish universal superiority or equivalence. See the [full analysis](research_evidence/revision_2026_12_30/README.md) for statistical uncertainty, all methods and limitations.

## Repository structure

| Directory | Role |
|---|---|
| [paper/](paper/) | Final article, plus preserved extended/historical manuscript |
| [presentation/](presentation/) | Current defense source; historical NotebookLM resources separated |
| [research_evidence/](research_evidence/) | Current numerical results, full-precision data, earlier evidence and integrity checks |
| [graph_al/](graph_al/) · [config/](config/) | Active-learning implementation and configurations |
| [graph_properties/](graph_properties/) | Graph corpus, entropy computation and regression |
| [docs/](docs/) | Protocols, reproducibility, literature and provenance |
| [scripts/legacy/](scripts/legacy/) | Earlier experiment/recovery entry points, not current benchmarks |
| [third_party/](third_party/) | Attributed third-party components |

## Inspect or reproduce

No training is required to inspect the published results. The repository includes the full-precision numerical tables and the comprehensive article PDF, source, and presentation source. The revised article, separate supplementary results, vector figures and [self-review report](paper/comprehensive/REVISION_REVIEW.md) are included in this repository. The author's three original revision ZIPs and the defense exports were delivered separately; hashes identify them in the [archive manifest](research_evidence/revision_2026_12_30/source_archives.json) and [submission manifest](docs/research/SUBMISSION_MANIFEST.json).

Windows CPU setup: Python 3.11 (64-bit), then `install.bat` if a compatible environment is not already available. For checking the supplied original ZIPs without training, from the repository root:

```bat
.venv\Scripts\python.exe research_evidence\revision_2026_12_30\verify_revision_archives.py .
```

For prospective experiments, the [five-seed protocol](docs/research/REVISION_PROTOCOL.md) and [timing follow-up](docs/research/TIMING_REVISION.md) identify the current runners: `run_overnight.bat`, `run_gnn_revision.py`, and `run_timing_revision.bat`. Existing output manifests pin the original source commits; do not resume old results against a different checkout. Earlier results and tools are preserved for historical comparison, not pooled with the revision.

## Attribution and licensing

The project extends the active-learning framework of Fuchsgruber et al. (ICML 2024) and adapts the ECHO graph-regression reference. Its contributions are the experimental design, structural acquisition extensions, feature ablations, and empirical analysis. See [NOTICE.md](NOTICE.md), [LICENSE](LICENSE) and [upstream documentation](docs/UPSTREAM.md). Dataset redistribution remains subject to applicable permissions.
