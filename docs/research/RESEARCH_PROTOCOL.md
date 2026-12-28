# Research protocol
## Verified
GitHub Actions run 51919519296, commit e229052048d9cb0c241a15b3e05b28bdb24a3a49: Windows and Ubuntu passed unit tests and 120-graph smoke benchmark. Artifacts 17901091618 and 17899969414. No accuracy claim until CSV inspection.
## Questions
1. Does structural entropy improve diameter and adjacency spectral radius prediction beyond conventional features?
2. Does structural entropy improve node acquisition over random and predictive uncertainty at equal budgets?
## Property evaluation
Use paired feature ablation, family-held-out and within-family held-out evaluation, independent seeds, MAE and runtime including feature extraction. Compare diameter with exact bounds and approximate two-sweep; spectral radius with numerical eigensolver. Density is exact from n,m; report rather than fit a redundant target. Largest connected component defines the graph; record discarded vertices. Scale to 100000 only after timing and resumability validation.
## Node evaluation
Keep existing CoraML baseline results. Compare degree entropy variation, predictive entropy, random, and independently implemented two-level structural entropy attribution and partition coverage. Do not call the latter SES or GraphPart reproduction. SES and GraphPart repositories have no identified license; do not copy source without permission. Use matched splits, initial pools and budgets, macro F1 and normalized AULC, paired seed differences. Avoid test labels in acquisition or tuning. For synthetic labels use independently generated SBM ground truth or controlled label permutations, not the same inferred partition used for selection. Report negative results.
## References
GraphWorld https://arxiv.org/abs/2203.00112
ECHO https://github.com/Graph-ECHO-Benchmark/ECHO
SES https://github.com/thu-vis/SE-based_sample_selection
GraphPart https://arxiv.org/abs/2201.09391
UQ https://arxiv.org/abs/2405.01462
Structural entropy https://doi.org/10.1109/TIT.2016.2555904
