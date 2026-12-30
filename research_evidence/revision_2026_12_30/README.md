# Instructor revision: final empirical analysis (30 December 2026)

This is the controlling result set for the five-seed protocol; the earlier 39-run, three-seed study and one-seed GCN experiment are historical and must not be pooled with these data. No further training was performed during this analysis. See [protocol](../../docs/research/REVISION_PROTOCOL.md) and [timing protocol](../../docs/research/TIMING_REVISION.md).

## Evidence and audit

Author-generated archives were independently opened with normalized Windows ZIP paths, CRC checked, and SHA-256 recorded in [source_archives.json](source_archives.json). For the 150 original AL runs and three timing reruns: raw tensor metrics and masks matched registered hashes; all 21 rounds per run were complete; acquisitions unique; final train masks matched acquired indices; split masks disjoint and exhaustive; validation/test fingerprints and initial labels matched within each dataset/seed. Loss histories finite and consistent with epoch counts; both complete test curves were independently reduced to final scores and normalized trapezoidal AULC. The regression audit checked 60 file hashes, disjoint 600-graph splits, paired IDs/targets, 200 recorded epochs per run and minimum-validation-loss checkpoint indices; MAE and R² recomputed from predictions. The selection benchmark has 360 unique, eligible records; cold+remaining totals match both CPU and elapsed time. Sequence match and suspension estimates in benchmark records are recorded assertions, not an independent rerun of each query. The 17 unit tests and four smoke runs were successful in the author's execution log. No independent retraining or recomputation of original test predictions from checkpoints was performed here.

All tables in this folder are derived text evidence (six decimal places for AL seed metrics, eight for regression, four for benchmark summaries). The large original ZIPs are retained by the author, not included in this commit; source hashes identify them. Full-precision metrics, raw models, logs and individual learning curves remain in those archives. Do not confuse this evidence index with a claim that all new binary archives are hosted in Git.

## Design and endpoints

Two citation graphs, undirected largest connected components (Cora-ML 2,810 vertices; CiteSeer 1,681). Five seeds 42–46; 15 strategies; 20 incremental queries and one initial label per class; one split and initialization per run. Labeled validation and test sets are separate. GCN cap 300 epochs with inherited validation early stopping; 21 fits per run. This is a transductive experiment; graph topology and features visible, test labels for evaluation only. The six-arm core crosses coverage absent/present with random, degree or fixed-partition structural ranking. The nine extra arms are exploratory. Degree ranking (named degree_matched in code) is a control ranking, not exact distribution matching. Hybrid uses a fixed 0.5 probability of global random selection, not a tuned mixture. The SES-style arm is a fixed-partition score variant, not a reproduction of the full published SES algorithm.

Primary endpoint: normalized Macro-F1 AULC, percentage scale, trapezoids from step 0 through step 20 divided by 20; final Macro-F1 and both accuracy metrics are secondary. Mean and sample SD over five seeds. [All seed-level measurements](active_per_seed.csv), [summary](active_summary.csv), [paired contrasts](paired_contrasts.csv), [2-by-3 factorial contrasts](factorial_contrasts.csv).

## Complete classification results (mean ± sample SD, %)

### Cora-ML

| Method | Macro-F1 AULC | Final Macro-F1 | Accuracy AULC | Final accuracy |
|---|---:|---:|---:|---:|
| SES-style coverage | 63.14 ± 4.88 | 72.54 ± 2.06 | 66.30 ± 5.45 | 74.96 ± 2.27 |
| Entropy reduction + coverage | 63.06 ± 6.81 | 71.19 ± 4.67 | 66.27 ± 7.01 | 73.61 ± 4.75 |
| Structural coverage | 62.82 ± 5.03 | 71.51 ± 2.72 | 66.36 ± 5.41 | 73.68 ± 2.86 |
| Degree coverage | 62.65 ± 5.21 | 71.30 ± 4.20 | 66.03 ± 5.58 | 73.71 ± 3.80 |
| H1 coverage | 62.65 ± 5.21 | 71.30 ± 4.20 | 66.03 ± 5.58 | 73.71 ± 3.80 |
| Hybrid coverage | 61.57 ± 4.77 | 71.47 ± 4.14 | 65.69 ± 3.73 | 72.86 ± 3.49 |
| Graph entropy variation | 61.07 ± 6.80 | 66.99 ± 5.84 | 65.94 ± 5.62 | 71.68 ± 6.43 |
| AGE | 60.81 ± 3.73 | 70.90 ± 3.96 | 64.91 ± 3.80 | 74.04 ± 3.20 |
| Predictive entropy | 57.75 ± 2.35 | 67.61 ± 6.81 | 61.16 ± 3.75 | 70.21 ± 6.74 |
| Degree ranking | 57.41 ± 3.94 | 62.32 ± 7.45 | 61.22 ± 4.26 | 68.11 ± 5.03 |
| Community coverage | 56.88 ± 11.04 | 65.97 ± 12.45 | 61.62 ± 9.19 | 69.71 ± 11.77 |
| Boundary coverage | 55.71 ± 6.38 | 66.70 ± 6.06 | 59.72 ± 8.39 | 69.79 ± 5.80 |
| Structural entropy | 55.11 ± 5.30 | 59.95 ± 5.74 | 58.71 ± 5.34 | 62.79 ± 5.49 |
| Random | 54.97 ± 9.81 | 61.40 ± 7.73 | 60.68 ± 9.03 | 69.07 ± 6.43 |
| FeatProp | 44.66 ± 8.14 | 56.06 ± 7.50 | 53.67 ± 7.80 | 63.93 ± 5.35 |

### CiteSeer

| Method | Macro-F1 AULC | Final Macro-F1 | Accuracy AULC | Final accuracy |
|---|---:|---:|---:|---:|
| Predictive entropy | 62.94 ± 7.04 | 68.12 ± 11.14 | 82.41 ± 7.22 | 85.89 ± 6.61 |
| Hybrid coverage | 61.33 ± 4.44 | 64.23 ± 4.74 | 83.62 ± 4.42 | 87.45 ± 2.36 |
| SES-style coverage | 60.46 ± 3.99 | 63.10 ± 3.89 | 82.49 ± 4.03 | 86.37 ± 2.10 |
| AGE | 60.05 ± 3.38 | 65.42 ± 3.82 | 81.01 ± 5.52 | 86.31 ± 2.27 |
| Degree coverage | 60.02 ± 4.30 | 64.81 ± 4.25 | 82.36 ± 4.24 | 87.09 ± 1.84 |
| H1 coverage | 60.02 ± 4.30 | 64.81 ± 4.25 | 82.36 ± 4.24 | 87.09 ± 1.84 |
| Random | 59.78 ± 4.79 | 66.06 ± 4.14 | 81.29 ± 4.99 | 86.49 ± 2.93 |
| Structural coverage | 59.39 ± 4.87 | 61.99 ± 4.75 | 82.73 ± 4.15 | 86.13 ± 1.00 |
| Entropy reduction + coverage | 59.18 ± 4.21 | 61.94 ± 5.41 | 81.40 ± 5.05 | 85.05 ± 3.23 |
| Degree ranking | 58.86 ± 3.05 | 60.18 ± 3.98 | 81.24 ± 4.59 | 84.74 ± 2.53 |
| Community coverage | 58.40 ± 6.24 | 65.48 ± 6.14 | 80.61 ± 5.72 | 86.37 ± 2.59 |
| Boundary coverage | 58.16 ± 4.62 | 61.68 ± 5.38 | 82.02 ± 4.96 | 85.05 ± 3.01 |
| FeatProp | 58.10 ± 4.44 | 61.00 ± 3.99 | 82.13 ± 3.80 | 85.29 ± 2.96 |
| Structural entropy | 57.92 ± 3.61 | 60.00 ± 1.70 | 80.65 ± 4.62 | 84.20 ± 3.13 |
| Graph entropy variation | 55.86 ± 4.13 | 59.94 ± 3.58 | 77.94 ± 6.57 | 82.34 ± 4.75 |

SES-style coverage leads mean Macro-F1 AULC on Cora-ML (63.14); predictive entropy leads CiteSeer (62.94). On Cora-ML, structural coverage leads mean accuracy AULC (66.36), SES-style leads final Macro-F1 (72.54) and final accuracy (74.96). On CiteSeer, hybrid leads both accuracy endpoints (83.62, 87.45); predictive entropy leads final Macro-F1 (68.12). No general best method can be inferred. Macro-F1 is preferred because class imbalance can make accuracy optimistic.

## Ablation and paired inference

Each difference uses the same seed, not independent samples from each method. Approximate 95% Student t intervals (df=4) and exact two-sided sign-flip sensitivity (32 sign assignments) are reported, unadjusted for multiple comparisons and conditional on exchangeability of paired differences. Different seeds reuse the same graph and may overlap in test nodes, so independence and generalization are limited. With five pairs, the minimum exact two-sided p is 0.0625: no exact result reaches 0.05. Intervals excluding zero in some comparisons are model-dependent descriptive signals, not contradictory proof of significance.

| Macro-F1 AULC contrast | Cora-ML mean [approx. 95% CI] | CiteSeer mean [approx. 95% CI] |
|---|---:|---:|
| Structural coverage − random | 7.85 [-0.32, 16.03] | -0.39 [-3.78, 3.00] |
| Structural coverage − community coverage | 5.94 [-2.52, 14.39] | 0.99 [-5.68, 7.65] |
| Structural coverage − degree coverage | 0.17 [-1.28, 1.63] | -0.63 [-3.01, 1.75] |
| Structural coverage − structural entropy | 7.71 [1.56, 13.86] | 1.47 [-0.98, 3.92] |
| Degree coverage − degree ranking | 5.24 [-0.53, 11.00] | 1.16 [-2.97, 5.28] |
| Structural entropy − degree ranking | -2.31 [-4.54, -0.07] | -0.94 [-2.15, 0.27] |
| Hybrid − random | 6.60 [-3.27, 16.46] | 1.55 [-2.10, 5.21] |
| Hybrid − structural coverage | -1.25 [-6.62, 4.11] | 1.94 [-0.99, 4.87] |

Mean coverage contrast averaged over the three ranking choices: +4.95 pp (5/5 positive seeds) on Cora-ML, +0.42 pp (3/5) on CiteSeer. Coverage-by-entropy-versus-degree interaction +2.48 pp and +0.31 pp. This does not identify a unique entropy mechanism: policies select different labeled sets and degree is strongly correlated with entropy. The most relevant control is degree coverage, not random alone. A pure entropy policy is weaker than degree ranking in mean AULC on both datasets, and coverage is associated with improved performance particularly on Cora-ML. The two-way factorial contrasts are descriptive policy effects, not a population-level ANOVA.

The entropy-free ablation is community coverage, i.e., uniform sampling from eligible communities. Substituting degree scores controls for the major degree signal. It recovers nearly all of the Cora-ML improvement over coverage alone (+5.76 versus +5.94 pp), and yields a larger improvement on CiteSeer (+1.62 versus +0.99 pp). No meaningful independent improvement is established for structural entropy over degree within the shared coverage policy. Do not claim equivalence: the uncertainty intervals are not formal equivalence tests.

## Mechanism and theoretical interpretation

Spearman rank correlations of structural score with degree: 0.9550 and 0.9016 (Cora-ML, CiteSeer); SES-style 0.9751 and 0.9448; entropy reduction 0.8334 and 0.8298; boundary degree 0.4724 and 0.4766; H1 exactly 1. The H1 node contribution is x log2(1/x) for x=d/W; its derivative is (ln(1/x)-1)/ln(2), positive for 0<x<1/e. This explains why H1 and degree yield identical rankings in the observed range, not a universal theorem for arbitrary normalized weights. In all 10 H1/degree coverage pairs, the query order and both entire metric curves are identical.

The fixed-partition two-level score is s_v=(d_v/W)log2(W_c/d_v)+(b_v/W)log2(W/W_c). The reduction relative to H1 is (d_v-b_v)/W log2(W/W_c). The SES-style variant removes the individual -d_v log2(d_v)/W term; this is not a claim of novel entropy mathematics or of replicating the optimized SES coding tree. See cited SES (Xie et al., 2025), GraphPart and UQ in the article. The distinct rankings are exploratory controls.

[Selected-node profiles](topology_summary.csv) explain the acquisition behavior: structural ranking concentrates 20 queries in a mean 4.8/5.8 communities and mean degree 55.45/32.47; structural coverage touches 20/20 communities with mean degree 13.51/14.98. Random touches 8.2/11.0, and uniform community coverage touches 20/20 with mean degree 3.12/2.64. Degree coverage also touches 20/20 at mean degree 13.97/15.64. These are descriptive topology statistics, not evidence of class-label balance or causal mediation. Hybrid samples intermediate coverage (14.8/16.6 communities) and improves AULC over random in four of five seeds on each graph, but beats structural coverage only on CiteSeer in mean AULC. Predictive uncertainty may exploit signals unavailable to topology-only methods.

## Regression: paired five-seed GCN study

The 600-graph subset and grouped 384/96/120 split protocol are inherited from the corpus study. For each seed, plain and entropy-readout GCN use the identical split, 200 epochs, train-only normalization, validation checkpoint selection. The RF uses conventional descriptors and the matched split. Seeds use overlapping test sets (17–26 shared IDs per pair), so these are not independent fresh corpora. Augmentation is a combined feature/architecture intervention; the effect is not a uniquely isolated causal contribution of one entropy component.

| Model | Diameter MAE | Diameter R² | Spectral radius MAE | Spectral radius R² |
|---|---:|---:|---:|---:|
| GCN | 2.179 ± 0.948 | 0.8010 ± 0.1311 | 0.625 ± 0.314 | 0.9685 ± 0.0252 |
| GCN + entropy | 1.661 ± 0.544 | 0.8729 ± 0.0678 | 0.557 ± 0.142 | 0.9719 ± 0.0116 |
| RF | 1.273 ± 0.178 | 0.9185 ± 0.0131 | 0.377 ± 0.040 | 0.9855 ± 0.0034 |

Diameter MAE reduces by 23.78% (ratio of means), improvement in all five seeds, paired reduction 0.518 ± 0.410, approximate t CI [0.009,1.027], exact p=0.0625. Spectral radius reduction 10.77%, improvement in two of five, paired reduction 0.067 ± 0.198, CI [-0.178,0.313], p=0.625. RF has lower mean MAE for both and wins all five diameter comparisons versus augmented GCN. These are conditional results, not a significance or general-superiority claim. [Seed data](regression_per_seed.csv), [summary](regression_summary.csv), [convergence](regression_convergence.csv).

## Epochs and cost

AL: 270,500 epochs in 3,150 fits; mean 85.87; 573 fits >100, 13 at cap 300. Regression: all ten validation minima after 100 (range 141–198); mean best standardized validation MSE through epochs 15,100,200 is 0.35403, 0.12266, 0.08808. Reduction from 100 to 200 is 28.19%; from 15 to 200 is 75.12%. This is within-trajectory validation improvement, not a controlled causal comparison of test scores against shorter training.

The author confirmed Windows sleep. Three timing reruns have identical masks/initial labels, acquisition order, actual/best epochs and both full test curves; max curve delta zero. Original performance remains primary. Original total elapsed 75,900.74s; replacing only the three valid timing measurements gives 40,913.92s (11h21m54s); other 147 records are screened, not certified sleep-free. [Rerun evidence](timing_reruns.csv).

Independent selection benchmark: 12 model-free strategies x 2 datasets x 5 seeds x 3 shuffled repetitions = 360 eligible sequences (7,200 acquisitions); no GCN fitting. Per-seed medians over repeats then across-seed mean/sample SD/median. [Timing summary](selection_timing_summary.csv). Cora-ML structural coverage median total 9.600s (cold 9.572s, remaining 19 queries 17.834ms); CiteSeer total 1.016s (cold 1.002s, remaining 13.921ms). These separately aggregated medians need not sum exactly. Community and degree coverage also incur community-partition setup; the benchmark does not isolate partition from score computation. Cached selection is cheap, but total structural cost is higher than random and unrestricted degree. CPU clock granularity, thermal/load variability, and hardware-specific costs limit generalization. No cross-model speed claim against AGE, predictive entropy or FeatProp; they were not timed in this independent benchmark.

## Limitations and disposition

- Same two transductive citation graphs and five seeds; no population generalization, no formal superiority or equivalence test. Exploratory arms and endpoint ranking are not held-out method selection.
- Balanced initial labels and separate labeled validation sets mean 20 denotes additional, not total, labels.
- Global CPU PyTorch RNG is not fully reseeded per phase in original implementation, although explicit acquisition streams and split fingerprints match. Do not describe the experiment as completely phase-isolated; prospective correction would define a new protocol.
- Classifier performance was not independently recomputed from per-node predictions; saved metrics were verified against hashes and aggregated. Regression predictions were independently reduced, not independently regenerated by running checkpoints.
- Preserve earlier RF/corpus and theoretical audits as separate evidence. Do not attribute observed changes between historical and current experiments solely to training length because checkpoints/protocol changed.
- Instructor requests completed: five seeds; mean/sample SD for final Macro-F1, accuracy and both AULCs; entropy removal and degree control; 300/200 epoch caps with actual epoch evidence. Additional retraining is not required to report these measured results. 

The defensible conclusion is conditional: entropy features complement a compact GCN for diameter prediction; in active labeling, community coverage and degree account for much of the benefit of structural selection. The study establishes useful empirical controls and a transparent distinction between topology information and label informativeness, not a new universally superior acquisition algorithm.

## Verify against the original archives

Place the three unchanged ZIPs in one local directory. With Python 3.11, NumPy, pandas and the project PyTorch environment, run from the repository root (do not use Python's optimized -O mode, which disables assertions):

```bat
.venv\Scripts\python.exe research_evidence\revision_2026_12_30\verify_revision_archives.py .
```

Use an explicit directory instead of `.` if the ZIPs are elsewhere. The checker validates archive SHA-256, raw hashes, masks, acquisitions, stored curves, training counts, regression predictions, timing reruns and benchmark records, compares the committed rounded seed-level tables, and exports full-precision CSVs to `results_revision_verified`. No fitting, dataset download, or changes to source ZIPs are required. Run on the supplied trusted archives only. The checker was exercised against the supplied originals before publication.

## Full-precision evidence tables

[Full-precision CSV directory](full_precision/) contains the transferred seed-level AL and regression measurements, 6,300 individual learning-curve points, 360 benchmark records, timing comparisons, profiles, convergence and contrasts. CSV text uses normalized LF line endings; the original ZIPs and archive hashes remain the authoritative binary evidence. The self-contained [final article](../../paper/submission.tex) and [Persian presentation source](../../presentation/build_graph_entropy_defense.py) use the current results.
