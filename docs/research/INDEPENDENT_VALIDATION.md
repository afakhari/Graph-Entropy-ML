# Frozen independent validation protocol

Purpose: independent CiteSeer evaluation of the existing structural entropy hypothesis, not tuning to beat Random on Cora-ML.

Methods: random, degree, feat_prop (existing sequential one-medoid adaptation, not original batch reproduction), structural_entropy, community_coverage, structural_coverage. Seeds 42,43,44; GCN; 100 max epochs; 20 single-node acquisitions; one split/init per seed; CPU. Primary endpoint normalized macro-F1 AULC; secondary final macro-F1, accuracy AULC and final accuracy. Report paired differences against random and community coverage, sample SD and individual seeds; no significance claims with n=3. Check identical initial sets and split masks, no repeated acquisitions, 21 steps, finite metrics. Balanced initial labels and validation label cost explicitly disclose. Do not select or tune methods using CiteSeer test outcomes. If negative, report negative and stop rather than repeatedly modify. No new architecture or CI. Existing FeatProp pool implementation only safe under single-node acquisition. Smoke first via runner dry-run then actual seed42 random; runtime not yet verified. Runner commit fd41fc65aead7aee051d9d34599793c186061b0c.

Windows CMD:
```bat
git pull
.venv\Scripts\python.exe run_matched_local.py --data citeseer --methods random degree feat_prop structural_entropy community_coverage structural_coverage --dry-run
.venv\Scripts\python.exe run_matched_local.py --data citeseer --seeds 42 --methods random
```
After inspecting smoke/full first run, continue all six methods with all three seeds; completed verified runs skip. No Cora rerun. CiteSeer download may require network. No new dependency intended.

References: https://proceedings.mlr.press/v235/fuchsgruber24a.html ; https://arxiv.org/abs/1910.07567 ; https://arxiv.org/abs/2108.00219 ; https://papers.nips.cc/paper_files/paper/2024/hash/6c5f877b2d78e093860ce9715e251dec-Abstract-Conference.html ; https://github.com/Yuanchen-Wu/RobustActiveLearning (README only in observed listing); https://doi.org/10.3390/e22101164 ; https://arxiv.org/abs/2410.02268 ; https://doi.org/10.1007/s00778-024-00870-z .
