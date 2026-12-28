# Core measured results — E01–E28

## Scope
10,000 synthetic connected simple graphs, six families; Random Forest for graph diameter and adjacency spectral radius. Exact density from n,m. E26/E28 graph-level GCN and entropy-readout GCN on a 600-graph subset, 384/96/120 train/validation/test, one seed, 15 epochs. Node classification via GCN with active learning on Cora-ML and CiteSeer, 21+18 matched runs, three seeds. No universal superiority claim. Full history and precise protocol: [research register](../graph_properties/RESEARCH_EVIDENCE_REGISTER.md).

## E21: RF feature ablation
MAE, lower is better; each comparison shares the same split. Previously inspected corpus, exploratory.

| Split | Target | Baseline | Raw H1/H2 | Normalized features |
|---|---|---:|---:|---:|
| WL grouped | Diameter | 1.073367 | 1.068419 | .994021 |
| WL grouped | Spectral radius | .177204 | .175531 | .164797 |
| Size | Diameter | 1.314216 | 1.308499 | 1.192615 |
| Size | Spectral radius | 1.139214 | 1.118100 | 1.072999 |

Normalized features reduce MAE by 5.81–9.25% within E21. Full table: [CSV](tables/entropy_feature_ablation.csv). E12 exact and two-sweep classical comparisons remain relevant: two-sweep diameter MAE .1475 on 2,000 graphs, exact diameter MAE 0, eigsh spectral radius MAE approximately 2.2e-15. Entropy extraction cost prevents claiming a general end-to-end speed advantage.

## E26/E28: matched graph-level GNN
| Model | Diameter MAE | Diameter R2 | Spectral MAE | Spectral R2 |
|---|---:|---:|---:|---:|
| GCN | 4.777018 | .138330 | 1.643182 | .814881 |
| GCN + normalized entropy | 4.023205 | .331732 | 1.672881 | .825030 |
| RF multioutput | 1.354311 | .912944 | .401151 | .984172 |

Diameter MAE decreases 15.78% vs plain GCN; spectral MAE increases 1.81%. RF wins both targets. One seed, known split, no independent generalization or significance claim. [Overall and family-level data](tables/gnn_entropy_comparison.csv). Both checkpoints' forward predictions independently reconstructed within 1e-4.

## E08/E13: active learning
Mean ± sample SD of normalized macro-F1 AULC, percentages; 20 single-node acquisitions per run. Blank denotes method not included in the matched benchmark on that dataset, not zero.

| Strategy | Cora-ML | CiteSeer |
|---|---:|---:|
| Random | 60.61 ± 4.80 | 62.94 ± 1.93 |
| AGE | 58.45 ± 7.50 | — |
| Predictive entropy | 54.30 ± 6.17 | — |
| Graph entropy variation | 55.97 ± 2.31 | — |
| Degree | — | 59.87 ± 5.71 |
| FeatProp (sequential adaptation) | — | 55.76 ± 8.57 |
| Structural entropy | 52.43 ± 11.35 | 59.86 ± 6.72 |
| Community coverage | 57.73 ± 5.00 | 62.89 ± 4.03 |
| Structural coverage | 58.78 ± 2.73 | 63.29 ± 4.23 |

All 39 final mask checks passed. Balanced oracle initialization and labeled validation set are additional assumptions/costs. No significance claim with 3 seeds. Structural coverage outperforms pure structural entropy on both benchmarks; not universally better than random.

## Mathematics and label structure
E20: 2,988 Graph Atlas partition checks and 600 sampled corpus checks, zero discrepancies outside 1e-10. Median Spearman correlation of node degree and structural score .942407 over 599 defined synthetic graphs. H2(P) for a fixed greedy-modularity partition, not optimized H2. E06: fixed topology/class counts with label permutations; marginal label entropy stays fixed while label informativeness changes. No classification trained for that controlled test.

Published external results are identified separately in [literature evidence](../graph_properties/LITERATURE_EVIDENCE.md).
