# Reproduction-first completion plan
Goal: complete both assigned research questions on CPU, minimize new code and experiments, preserve provenance and report negative results.

## Reuse priorities
1. Existing ICML 2024 UQ framework and existing AGE configuration before adding acquisition algorithms.
2. Existing local Cora-ML results and CI artifacts; inspect them before rerunning.
3. SMOL https://github.com/leotrs/smol (MIT code): investigate bulk export, data license, availability and schema. README reports 11,989,764 connected graphs up to 10 nodes with diameter and spectra. These small graphs are not a substitute for larger-graph generalization. Do not assume bulk access is available.
4. Official ECHO dataset and splits, already vendored loader. Use published leaderboard as literature, not locally reproduced results.
5. Existing GraphWorld-derived generator if original graph generation is required or ready datasets are insufficient.

## Minimal experiments
A: Random forest for diameter and adjacency spectral radius, paired conventional features vs entropy, same train/test graphs. Include family/size holdouts, MAE, R2 and feature-inclusive runtime against exact and approximate classical methods. Density is computed exactly, not predicted from n,m.
B: Existing GCN with Random, AGE, degree-entropy variation and structural entropy. Matched initial pools, seeds, budgets and splits; inspect AGE implementation and test Hydra integration first. Cora-ML and CiteSeer proposed; reuse existing results only when protocols match. Macro-F1 and normalized AULC.
C: Reuse acquisition traces and existing controlled SBM experiment for label entropy, LI and homophily; no new model training required for descriptive analysis. Unknown labels never enter acquisition.

## Published evidence
Active Learning for Node Classification: An Evaluation, Entropy 2020, https://doi.org/10.3390/e22101164, Table 3: CiteSeer GCN macro F1 at 40 queries, 30 runs: AGE 61.5 +/- 3.7, Random 58.4 +/- 6.9, Entropy 60.1 +/- 8.1. Not directly comparable with our Cora-ML accuracy.
Reconstruction for Powerful Graph Representations, NeurIPS 2021, https://papers.neurips.cc/paper_files/paper/2021/hash/0d8080853a54f8985276b0130266a657-Abstract.html, Table 1: original GIN diameter log MSE 0.588, spectral radius -2.130; n-1 reconstruction -0.195 and -2.732. Literature only.
SES https://arxiv.org/abs/2410.02268 uses sample similarity graphs, not identical to citation graph node acquisition. GraphPart https://arxiv.org/abs/2201.09391 is a relevant representative-selection reference. Full reproduction of either is optional, not a prerequisite. Do not copy unlicensed source.

## Stop rules
No new architecture, broad hyperparameter search, full external repository integration or 100k generation until a demonstrated requirement. Freeze protocol before inspecting test results. Confirm whether instructor requires generation rather than collection and whether GNN is mandatory. Do not claim a best method or guaranteed grade. Separate published, reproduced and original results.
