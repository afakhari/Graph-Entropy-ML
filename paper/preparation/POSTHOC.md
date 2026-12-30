# Additional evidence extracted before writing

All analyses below are exploratory/post-hoc. The primary endpoint remains the original 20-query normalized Macro-F1 AULC. The script [derive_preparation.py](derive_preparation.py) extracts full precision from the author's original archives, verifies stored values and renders figures; no training or test-set policy optimization.

## Budget-prefix sensitivity
Each prefix AULC uses the original step 0 through step B, trapezoidal area divided by B. Values are paired differences in percentage points (mean over five seeds); B is an analysis axis, not a tuned budget.

| B | Cora structural−random | CiteSeer structural−random | Cora structural−degree coverage | CiteSeer structural−degree coverage |
|---:|---:|---:|---:|---:|
| 5 | 3.739 | 3.827 | −0.959 | 0.996 |
| 10 | 6.521 | 2.153 | 0.681 | 0.436 |
| 15 | 7.523 | 0.545 | 0.529 | −0.107 |
| 20 | 7.851 | −0.387 | 0.173 | −0.631 |

At B=5 CiteSeer structural exceeds random for all five seeds; at B=20 three of five and negative mean. Hybrid−random prefix means Cora 4.152, 4.734, 5.198, 6.597; CiteSeer 3.699, 3.048, 2.129, 1.552. Correlated prefixes are not independent replicates. Do not claim a significant short-budget advantage or tune budget on the test set.

## Observed label balance and topology
The saved acquired_class_distribution contains all labeled training vertices including initial balanced pool. Reconstruct counts at each step; each query increments exactly one class. Calculate normalized Shannon entropy H(Y_train)/log2 K; this is an after-query diagnostic only.

| Policy | Cora final label entropy | CiteSeer final label entropy | Cora classes with extra label | CiteSeer classes with extra label |
|---|---:|---:|---:|---:|
| Random | .907 | .820 | 6.0 | 4.2 |
| Degree ranking | .909 | .782 | 5.6 | 3.8 |
| Structural entropy | .911 | .711 | 5.8 | 3.0 |
| Community coverage | .916 | .802 | 6.2 | 4.2 |
| Degree coverage | .905 | .775 | 6.2 | 3.6 |
| Structural coverage | .921 | .771 | 6.4 | 3.4 |
| Hybrid | .901 | .770 | 6.4 | 3.4 |

CiteSeer coverage touches 20 distinct communities, but structural coverage has lower observed class entropy than random. Structural entropy alone is especially concentrated in label counts. This is consistent with community coverage not ensuring class coverage; no causal mechanism or per-class prediction result inferred.

Recomputed per-node degree/H1/H2/SES/reduction relations for all ten diagnostic files. Both graph partitions stable across seeds:
| Graph | Nodes | Edges | Communities | H1 (bits) | H2(P) (bits) | max d/W | rho degree/structural (Spearman) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Cora-ML | 2810 | 7981 | 35 | 10.752119 | 8.082165 | .015412 | .955043 |
| CiteSeer | 1681 | 2902 | 34 | 9.957923 | 6.494214 | .014645 | .901633 |

Both maxima are below 1/e, sufficient for H1 ordering to equal degree ordering on these graphs. H1 vs degree coverage: identical all 20 query IDs in order, all ten runs. Structural coverage vs degree coverage shares 14.4/13.6 of 20 IDs on average (Cora/CiteSeer) but only 3.2/3.2 at the same step. This explains why equal-ish aggregate scores need not imply identical policy. Structural vs unrestricted degree shares 17.8/16.4 IDs.

## Graph-level regression error analysis
For each paired seed, join the 120 predictions by graph ID and target. Six-family generator cycles ID modulo six in benchmark.py. Calculate within-family MAE per seed then average across five seeds (not treating 600 test appearances as independent graphs). Plain−entropy MAE improvement by family:

| Family | Diameter | Spectral radius |
|---|---:|---:|
| ER | .705 | −.153 |
| BA | .623 | .211 |
| WS | .616 | .118 |
| SBM | .701 | .144 |
| Tree | .269 | .163 |
| Geometric | .172 | −.112 |

Diameter mean improves in all six families, not all seeds within every family; spectral gains are heterogeneous. 384/600 diameter and 324/600 spectral test appearances have improved absolute error. They include overlapping graph IDs across seeds. Do not treat these as independent binomial trials. Mean diameter error remains higher on trees. RF still has lower overall mean MAE.

## Convergence and time
All 3150 AL accepted checkpoints reconstructed using min_delta=.001; 1584 differ from literal argmin (by design). Mean epochs Cora 72.733, CiteSeer 99.013; 186 and 387 fits exceed 100, respectively. Total 573 >100, 13 reach 300. Regression minima 141–198, all after 100. This supports the increased cap but not a controlled test-score comparison of caps.
Structural coverage median cold fraction (computed within repeat then median within seed and across seeds) is .997467/.985502, median remaining-query cost .938637/.732674 ms per query (Cora/CiteSeer). Cold query includes preprocessing and selection; not separately measured community detector time. The timing benchmark verifies matched sequence assertions and no recorded material sleep, not independently re-executed queries here.

## Generated asset inventory
The tested generator emits 17 CSV tables and 11 figures, in PDF vector and PNG forms. Core F1/accuracy curves (mean; SD shading for random and structural coverage), prefix paired AULC (approximate t intervals), observed label balance, community profiles (mean±SD), degree-score scatter, family MAE, regression validation trajectories, AL epoch histogram, selection timing (log scale, separately aggregated medians), and a didactic P4 entropy example. Use these files and the original historical RF figures in the integrated manuscript. The local figure montage was visually checked. No model output simulated.
