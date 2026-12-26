# Project state — 2026-12-26

Repository: https://github.com/afakhari/Graph-Entropy-ML
Working branch: research/graph-properties. Main intentionally untouched by research changes so far.
Read AGENTS.md and graph_properties/REPRODUCTION_FIRST.md first.

## Verified implementation
- Original ICML 2024 UQ framework, existing AGE config, local graph entropy and degree entropy variation.
- graph_properties/benchmark.py: six graph families, LCC, diameter, adjacency spectral radius, exact density, H1/H2, RF feature ablation.
- GraphWorld ER adaptation with Apache license and provenance.
- node_selection.py: independent H2 attribution and static coverage; not SES or GraphPart reproduction.
- Structural entropy acquisition integrated in data_attribute.py with cache; actual GCN/Hydra run not yet verified.
- label_metrics.py and label_experiment.py: evaluation-only metrics and controlled SBM label swaps.
- CI run 51920405420 completed successfully for commit a0640de7e9668ff78f10c40d91b968b95fb989d9. Inspect artifacts before repeating.
- third_party/echo: official MIT PyG loader and minimal GCN example copied unchanged, NOTICE records blob IDs and published leaderboard. Not executed; not GRIT.
- Reproduction-first plan commit 5f210989df38313c9f09ab39bc348d7df8ac64cc.

## Existing user experiments
Prior conversation reports 15 Cora-ML runs, five methods x three seeds, 20 acquisitions, CPU. Random performed best on average. Recover original ZIP/CSV before quoting exact numbers; do not treat chat summary as raw evidence.

## Next actions, in order
1. Retrieve and analyze existing CI artifacts and user result files; preserve provenance.
2. Inspect AGE config and implementation, metric definitions (macro vs micro F1), and structural acquisition integration; minimal smoke test if needed.
3. Verify SMOL bulk data availability and separate data license; do not assume API supports 100k export. Verify ECHO dataset license and official splits. Decide whether generation is required by instructor.
4. Complete CPU property benchmark with comparable exact/approximate baselines, timing and held-out size/family tests; use existing data before generating more.
5. Minimal matched acquisition comparison using existing framework and published settings; reuse prior runs only when protocols match.
6. Analyze label entropy/LI/homophily, write report with separate literature and own results, prepare Windows run instructions and reviewed release.

## Deferred
Full SES/GraphPart reproduction, GRIT training, new GNN architecture, broad tuning, university GPU. No claim of guaranteed superiority or grade.

## Open limitations
No verified SMOL bulk download, no ECHO run, no verified integrated structural acquisition run, no final 100k dataset, no final report. Current handoff is a snapshot, not an automatic synchronization mechanism.

## Latest recovery
CI Ubuntu artifact and original user ZIP recovered and inspected; see graph_properties/EXISTING_RESULTS.md. AGE source inspected; next verify metric implementation and single-query integration, then SMOL bulk availability. No new training. Preserve existing results.

## Metric and data-source audit
Trainer base.py previously omitted average in torchmetrics f1_score (default micro). Commits 4ccb60f8520146e223b20c8ae47fab7a9de66b31 and 3893982ada941b1da766adba99daf7d110de40df retain legacy f1 explicitly micro and add macro_f1 separately. Integration/export not yet tested. SMOL api/main.py exposes /search (limit 1000, offset) and /search/export (limit 10000, offset fixed zero); scripts/export_to_sqlite.py requires source PostgreSQL access. No public bulk snapshot or data redistribution license verified. Do not scrape 100k records without permission. Next inspect export pipeline and validate macro F1 and AGE/structural acquisition on CPU, then choose data source. No new training performed.

## Export audit
aggregate_results/save_results and export_results.py enumerate metric keys dynamically, so macro_f1 is eligible for PT and CSV export without changing legacy F1. Added macro_f1/test and macro_f1/val plots and standard evaluation logging/AUC config (commits e4c2354de17bcaf97a84febe5adc07488f553693 and 4bfe560c4a849dc42a1a3f4e63585f14ce376fc5). Static audit only; runtime not verified. Old scalar metrics cannot reconstruct macro F1; checkpoint re-evaluation requires exact data/split/model state and cannot recover full curves from final checkpoints alone. Next verify exporter with synthetic metric fixture, then minimal CPU integration. No training rerun.

## Export regression validation
Added test_export_results.py (96f87956e5887bf6b78a5abc9e7a7fb3845e748a) using deterministic legacy/new metric fixtures; checks final macro F1, normalized AULC, legacy compatibility and plots. Added CPU-only CI workflow export-tests.yml (0ba1656081e48a8089393f862c33350de1f7fe6b). NumPy <2 pinned in this test to match existing np.trapz API. No model training. Workflow outcome pending verification. Next check CI, then inspect checkpoint loading and integrated acquisition. Do not treat synthetic fixture as research evidence.

## Checkpoint recovery
main.py saves final model state and four masks per split/init. Added recover_final_metrics.py (9745b5b93fdf6e7eeba598c530583221d62459ec), CPU inference only, strict weights and mask checks, accuracy agreement against original saved metrics before reporting macro F1. Draft not runtime verified; original resolved config, identical dataset/preprocessing and trusted checkpoints required. No historical full curve recovery from final checkpoints. Export CI run 51921722129 was in progress when checked. Next verify CI and recovery on one original checkpoint before batch use; do not train again merely to recover final metrics.

## Dataset decision (supersedes earlier SMOL investigation priority)
See graph_properties/DATASET_DECISION.md. Primary 100k generated diverse graphs using existing generator; McKay CC BY 4.0 small graphs and ECHO external validation only. SMOL dropped as dependency. Next implement topology persistence and size holdouts, time 1k before scaling. Export CI 51921722129 and property CI 51921722059 both confirmed success. No full corpus yet.

## Dataset implementation
benchmark.py now persists graph6, seed, original_n (65278ef7c60dee316e8680231fc14bc6b3a1f4af), resumes CSV by ID and seed and prints generation timing (5837488a1091a995b910b8b460dd2e6ba326c0f3). Dataset pilot workflow (2370cf18728e5d8b4aab10e6f587b9ff8c567506) runs 120 then resumes to 1000, validates topology/count/finite targets and reports exact graph6 duplicates. Pending CI outcome. Exact graph6 equality is not isomorphism detection. Still need generation parameter persistence, robust partial-write handling, duplicate-group split and size holdouts before final corpus. No 100k generation claimed.

## Verified 1000-graph pilot
Run 51922341129 and property validation 51922341077 succeeded. Artifact 17902056381 downloaded; CRC and SHA256 93f1a0d4819e11e5b3e8482ba82b7a729123f459c3b7728fccd66f379ebdc425 verified. graphs.csv 1000x15, prediction.csv 24 rows. Family counts 167,167,167,167,166,166. Exact graph6 duplicates zero (not isomorphism proof). Retained n 5–100, mean 62.508; original n 30–100. Mean family-held-out MAE diameter 2.836761 base vs 2.718919 entropy; spectral 1.583447 vs 1.634350. Pilot only. Next preserve artifact and extend to 10k using same rows; add size holdout and timing before 100k. No full corpus yet.

## Additional actual pilot evaluation
See graph_properties/PILOT_EVALUATION.md. Existing 1000 graph artifact read directly, fixed 800/200 split and size holdout executed locally, learning curve fixed test, classical two-sweep MAE .165 vs RF entropy 1.155904. Entropy helps diameter fixed split but worsens size holdout. ECHO loader normalization verified; dataset license remains unresolved. No new graphs. Next prioritize reproducible evaluation and matched node acquisition; scale data only with justified need and frozen independent test.

## Coverage acquisition integration
Added COMMUNITY_COVERAGE and STRUCTURAL_COVERAGE enum (d3c15f0f6bde588a03b721531f09a354bb6c2ef9), integrated acquire_one with cached modularity partition and entropy scores (80e9be89711c925aee12d7feaf7c463025c55770), Hydra configs df1542f75dd945820c02f892a006071dcd77cb61 and 87f3d9072a429031ffd2a5e19636347bf3b883ea. Coverage prioritizes minimum count of already labeled nodes among communities with eligible candidates, random tie within eligible nodes for coverage-only, max structural entropy for combined. Reject balanced oracle mode. No unknown labels used by these strategies. Static implementation only; next test actual Hydra/GCN integration, including mask device and generator compatibility, then matched Random/AGE/structural/coverage/combined. Not SES or GraphPart reproduction. No new training or performance claims.

## CPU integration smoke
Workflow .github/workflows/acquisition-smoke.yml commit 11009ada9714488fd7140c0b2d4f67cc2c7b4531 uses existing pinned dependencies, CPU Cora-ML, seed42, 1 split/init, 5 epochs and 2 acquisitions for Random, AGE, structural entropy, coverage, combined. Exports artifacts. Smoke only, not performance evidence. Check actual run and fix failures before full matched experiment.

Smoke run 51923377063 failed before job creation due to YAML line 24 (`--only-binary=:all:` in plain scalar). Fixed with block scalar in commit 3909687d366bd140810ee93d26a2d2a8870c5fe3. Check replacement run before claiming integration success.

## Verified acquisition smoke and matched benchmark
Run 51923511013 succeeded all five strategies and export. Artifact 17903135222 CRC and SHA256 386b4d5cd541a7858adab40ef7e4d454a8fd17a9c7526099288c133b5b05b987 verified. Same seven initial nodes across methods, no repeated acquisitions within each method. Final test accuracy/macro F1: random .316071/.222111; AGE .392857/.235724; structural entropy .260714/.142948; community coverage .366071/.233651; structural coverage .500000/.359774. Smoke only (5 epochs, 2 queries, one seed), not superiority evidence. Added matched benchmark workflow f8104967d112e31af53d915b783b3cf18f3436fe, seven strategies including predictive entropy and degree entropy variation, seeds 42/43/44, 100 epochs, 20 queries, same CoraML GCN protocol. Separate artifacts per seed; aggregate after completion and check masks, initial pools and paired differences. Balanced initial pool oracle limitation retained for comparability. No full benchmark result yet.

Benchmark run 51923850088 seed42 failed before training with HTTP 503 Backend.max_conn reached downloading Cora-ML (user log). Commit a23bda6a1651af46209ee62ed6e097a5c75f3f54 adds direct raw GitHub download, curl retries, atomic rename, NPZ CRC validation, raw dataset cache and serial matrix jobs. No changes to scientific protocol. Verify new run; check other original seed jobs before reusing outputs. Cache effectiveness and download success not yet verified.

## Local-first compute policy (user requirement)
Conserve GitHub Actions quota. All five research workflows are manual-only. Do not dispatch CI or rerun jobs without explicit user approval; prefer existing artifacts, local lightweight checks and Windows CPU execution by the user. Provide exact local commands and preserve results/resume where practical. Existing runs are not automatically cancelled by workflow edits. Keep main unchanged.

## Mandatory research documentation and presentation
Maintain graph_properties/RESEARCH_EVIDENCE_REGISTER.md after each research session. Record all experiments, literature investigated, negative results, rejected alternatives, provenance and decisions. Verify original bibliographic sources before submission. Final Persian report and presentation must include this evidence, with full tables and literature in appendices as needed. Preserve raw artifacts before expiry. No CI triggered intentionally for documentation.

## Evidence preservation
All five original archives CRC checked; backup with SHA256 manifest delivered to user. See RESEARCH_EVIDENCE_REGISTER.md for recovered local entropy and smoke AULC metrics. Benchmark 51924257240 still training seed42, no artifacts at check. No new CI initiated. Next prepare local continuation and verify bibliography; preserve final benchmark artifacts when available.

## Local matched runner
Added run_matched_local.py commit 71584062cc473641ae6207d661135565c843058b, mirrors matched CI protocol, supports --dry-run, --seeds, --methods, --out, verifies completed metric file SHA256 and 21 steps for accuracy/macro F1, refuses unverified partial directories. Static review only; Windows runtime and actual training not yet tested. Resume at completed-run granularity, not within training. Do not duplicate active CI runs; inspect existing artifacts first. No new CI dispatched.

## E10 audit / E11 supplementary evaluation
Uploaded property_results_10000.zip CRC OK, SHA256 c223453eef167e5e2f33fc3d000c105dc151f7d08bb6296958643ac4db8d4c37. 10000x15, no missing, contiguous IDs, seed42, no exact graph6 duplicates, all decoded connected and n/m agree, density max residual 9.72e-17, no H2>H1, five excess WL hash occurrences (not proof of isomorphism). GroupShuffleSplit by default WL hash, random_state42, 8000/2000; size split n<=80 vs >80 7329/2671. RF60 minleaf2 seed42, same base/entropy features. MAE/R2 baseline vs entropy: group diameter 1.073367/.931685 vs 1.068419/.932417; group spectral .177038/.995624 vs .175494/.995584; size diameter 1.314216/.932586 vs 1.308499/.930980; size spectral 1.138912/.932495 vs 1.120599/.932912. Exploratory single split, no significance claim. CSV delivered separately. No CI. Next preserve benchmark artifacts and decide 100k requirement; no evidence of large within-family entropy gain.

## E08 partial matched benchmark — seed 42 verified
Run 51924257240: seed42 success, seed43 running, seed44 queued at check. Artifact 17903049287, CRC OK, SHA256 0b80839c90f0a99287447f325c96430d814c5c71d87328db3c1a47e0aa5365c6. Each method has 27 distinct acquired nodes, 21 steps for accuracy/test and macro_f1/test. Final accuracy, final macro F1, accuracy AULC, macro F1 AULC respectively: random .73392856/.71766216/.58767858/.55172199; AGE .65892857/.57735157/.54901786/.49825576; predictive .71071428/.66067487/.51665179/.47281365; variation .62142855/.62061304/.55754464/.54052303; structural .63928574/.53975368/.46200893/.39811499; community .63928574/.61752707/.52236607/.52139352; combined .71071428/.68420511/.60102678/.57839761. Combined leads both AULCs in this single seed, random leads endpoints. No general superiority claim. Rechecked primary literature SES ICLR2025 https://proceedings.iclr.cc/paper_files/paper/2025/hash/92ce40962b4098f7bf6eed33128fc606-Abstract-Conference.html ; GraphPart TMLR2023 https://sled.eecs.umich.edu/publication/ma-2023-tmlr-active/ ; GraphWorld KDD2022 https://research.google/pubs/graphworld-fake-graphs-bring-real-insights-for-gnns/ ; ECHO ICLR2026 https://zenodo.org/records/19185560 ; Active Learning for Node Classification evaluation https://pmc.ncbi.nlm.nih.gov/articles/PMC7597335/ . Next aggregate remaining seeds, verify split masks and initial pools, classical timing and independent validation. No new CI.

## E08 complete and E12 classical timing
All three jobs of run 51924257240 succeeded. Artifacts 17903049287,17904128710,17904652515 CRC and SHA256 verified against provider digests. Each seed has identical initial node sets across seven strategies, 27 distinct acquired nodes per method and 21 metric steps. Mean ± sample SD percentage points, columns final accuracy, final macro F1, accuracy AULC, macro F1 AULC:
Random 73.33±3.48,72.18±1.65,63.29±4.80,60.61±4.80
AGE 70.24±3.94,67.26±8.40,61.33±6.99,58.45±7.50
Predictive 71.37±1.54,65.33±1.13,59.58±7.69,54.30±6.17
Variation 63.51±4.88,58.49±9.58,58.95±3.45,55.97±2.31
Structural 66.07±4.51,62.50±7.44,55.92±10.48,52.43±11.35
Community 69.76±5.89,68.50±5.89,59.51±7.53,57.73±5.00
Combined 67.38±5.78,65.16±4.57,61.11±3.38,58.78±2.73.
Combined loses to random on aggregate; macro AULC paired differences approximately +2.67,-5.74,-2.41 pp. Do not tune against test results. E12 same 2000 grouped holdout, predecoded graphs, single CPU thread for main comparison: exact diameter MAE0/time1.361124s, two-sweep .1475/.126912s, eigsh MAE2.20e-15/1.592474s; RF diameter base 1.073367/.018009s, entropy1.068419/.018123s; spectral base .177038/.021506s, entropy .175494/.020837s. RF training .95–1.43s each. Separate feature timing pass base1.175725s, extra entropy11.563389s (same formula, independently implemented; excludes graph decoding; single timing pass). No end-to-end speed advantage for entropy RF on these small graphs. Archive graph_evidence_latest.zip CRC OK delivered, includes raw three seeds, 10k corpus, scripts, CSVs and SHA256 manifest. No new CI. Next prioritize independent dataset and frozen protocol; avoid test-driven tuning. 100k still conditional on instructor requirement.

## Independent validation decision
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

## E13 — Independent CiteSeer validation completed and audited
User CPU archive results_matched_citeseer.zip SHA256 fb11c4862ccb13e07e4be9571984a4ba2a3baf8fa9b971674ab7be89416624cd. 18 runs (six methods, seeds 42–44), not 21. CRC passes; all 18 completion marker metric SHA256 match; final train masks exactly match 26 distinct acquired nodes, six initial and 20 single acquisitions; validation/test and original eligible pool identical across methods within seed, final masks disjoint. Counts train26/val333/test333/pool989, total1681. Validation labels and class-balanced oracle initialization must be disclosed.
Mean normalized macro-F1 AULC percent: random 62.9361, degree 59.8724, feat_prop 55.7585, structural_entropy 59.8559, community_coverage 62.8921, structural_coverage 63.2949. Combined paired differences versus random +1.1470,+2.2033,-2.2739 pp; versus coverage +6.9895,+1.5980,-7.3792 pp; versus structural entropy +0.4606,+3.6334,+6.2229 pp. No significance or universal superiority claim. Cora-ML combined 58.78 vs random60.61 and pure entropy52.43. Stop new training; finish evidence audit and report. Degree/entropy overlap is not direct score correlation. 100k generation remains conditional on instructor requirement. No CI dispatched.

## E14 — Cora-ML final mask audit and evidence archive
All 21 Cora-ML runs passed direct checkpoint mask audit: 27 train, 560 validation, 560 test, 1663 remaining pool; identical validation/test/original eligible pool and seven initial nodes across methods within seed; disjoint masks; exact agreement of final train mask with acquired nodes; 20 single acquisitions and no duplicates. Together with E13, 39/39 matched runs pass mask checks. Audit scripts and CSVs archived in graph_evidence_complete.zip (49,133,577 bytes; SHA256 e419a99f470e2c80a87c124e89cc04591d1b6989763ccff97f5c8ae4a6d3ade5), CRC checked including immediate nested archives. Archive delivered to user, not uploaded to GitHub. Mask checks do not prove absence of all leakage; validation labels and oracle initialization must be disclosed. No new training or CI. Remaining: original-source bibliographic verification, report/slides, direct degree-score correlation if topology available, 100k only if required.

## E15 — Primary-source bibliography recheck
Verified publisher PMLR 235:14275–14307 (2024), Fuchsgruber, Wollschläger, Charpentier, Oroz, Günnemann, Uncertainty for Active Learning on Graphs, https://proceedings.mlr.press/v235/fuchsgruber24a.html . Verified Madhawa and Murata, Entropy 22(10):1164 (2020), https://doi.org/10.3390/e22101164 : 12 datasets, no universal winner, 40 acquisitions/30 runs, no validation set; Table 5 CiteSeer AGE GCN macro-F1 61.5, not directly comparable to our different graph/preprocessing/budget/validation. Verified Ma, Ma, Chai, Mei, Partition-Based Active Learning for Graph Neural Networks, https://arxiv.org/abs/2201.09391 (2022 preprint): partition and representative selection, conceptual inspiration only. Remaining references require individual verification. No new experiments or CI.

## E16 — Report draft preparation
Persian Markdown draft graph_report_draft.md generated from matched_summary.csv, citeseer_per_seed.csv and property_10000_validation.csv, with methods, all main result rows, classical comparison, label experiment, limitations and core references. Delivered as draft, not final typeset report. No new training or CI. Remaining: full bibliography verification, final report and slides, instructor confirmation of 100k requirement. Avoid repeating status-only work.

## E17 — Learning curve extraction and deliverables status
Extracted all 819 macro_f1/test observations (39 runs × 21 steps) directly from four raw ZIPs; verified finite values and exact step sequence. Generated learning_curves.csv (mean/sample SD per dataset/method/step) and curve_Cora-ML.png, curve_CiteSeer.png. Cora-ML combined vs random at steps 5/10/15/20: 56.1482 vs 54.5261, 62.0263 vs 61.3475, 67.4693 vs 73.5659, 65.1573 vs 72.1791 percent. Descriptive only; no post-hoc budget selection. Initial Word/PDF and 11-slide deck delivered in prior turn, not final comprehensive versions. No new training or CI. Remaining bibliography, integration of curves into deliverables, instructor requirements.

## E18 — Deliverable consolidation
Version 2 Word/PDF (6 pages) and PowerPoint (13 slides) include learning curves. Prepared defense_notes.md aligned to actual slide order, suggested 12–15 minutes, technical Q&A, and graph_submission_review.zip containing v2 documents, defense notes, learning curve CSV/PNGs and complete evidence archive. ZIP CRC verified. Delivered to user; binaries not committed. No new experiments or CI. Remaining: comprehensive literature and experiment appendix, final visual QA, instructor confirmation of 100k and property-prediction GNN requirements. Do not claim final submission readiness.

## E19 — Persian research appendix
Added graph_properties/RESEARCH_APPENDIX_FA.md with E01–E18 chronology, full E10 family MAE table, provenance, rejected alternatives and local reproduction commands. Derived from registered evidence, not new raw audit. No CI or training. Bibliography and instructor requirements remain open.

## E20 — Independent structural entropy validation and licensed reuse
2026-12-26. Reviewed actual source and licenses of SuuTTT/selib, Wu-Junran/SEP, c0mm4nd/structural-entropy-community-detection, SES, SE-GSL and ECHO. selib MIT LICENSE and metrics.py copied unchanged, destination blob IDs exactly match upstream: 43f5af7cf28bb4845e1536e6503b3893a7712b3b and ea9377deaef7948410d4609e925435efaed6a115 (commits a8bf4a89581e78668c85e8a3402c8a05c494a5f7, 25da9f7bf9e462a43b29b045b0fed956459b2d28). NOTICE commit 759faae15b4e74da27571fa8c5cb8e8e7365bdbe; frozen protocol 9460503dec235c58dca33ffd7f81e0c6384e437e. SEP MIT codingTree.py uses volume +1 smoothing; not directly interchangeable. c0mm4nd MIT source calculates induced-subgraph degree entropy, omits global weighting/cut terms; rejected as equivalent H2. SES https://arxiv.org/abs/2410.02268 uses Shapley attribution and similarity graphs; no identified code license; conceptual reference only. SEP paper https://proceedings.mlr.press/v162/wu22b.html ; Li and Pan https://ieeexplore.ieee.org/document/7456290/ and https://doi.org/10.1038/srep26810 . ALINC 2026 BSD-3-Clause addresses graph-level queries in inductive multiple-graph settings, not directly compatible. No new framework dependencies.
entropy_audit.py commit dce07f40adf915433df0ad2c52a0ab59b492f2d6, local source blob b1dc625af05384255fad78eada59e5ce4474f2c6 matches remote. Existing node_selection.py blob ede5485a9a873d53f478400d3d5c6e9c08dd0197 and selib module verified locally by git hash. Actual audit: 996 connected nonempty NetworkX Atlas graphs, 3 partitions each = 2988 checks, max reference error 8.88e-16; stratified 600 original graphs, 100/family, max H1 stored error 1.68754e-14, H2 stored/reference error 6.21725e-15, zero failures at 1e-10. Degree versus node score Spearman median 0.942407 among 599 defined graphs; ER .972535, BA .939245, WS .884323 (99), SBM .964190, tree .893383, geometric .957556. Not direct correlation on citation datasets. Raw CSV entropy_reference_audit.csv SHA256 61b23ef2c9429ab2bfe7b006b289ecd1eac9dd01d17392662d4c35ff444a4330 delivered user. H2(P) fixed greedy-modularity partition, not optimized H2. H1 entirely determined by degree sequence.

## E21 — Frozen exploratory feature ablation
Actual 20 RF fits on existing 10k corpus (input SHA256 c223453eef167e5e2f33fc3d000c105dc151f7d08bb6296958643ac4db8d4c37). Python 3.13.5, NetworkX 3.6.1, SciPy 1.17.0, sklearn 1.8.0, NumPy 2.3.5. RF60, min_samples_leaf=2, seed42, n_jobs2; grouped WL 8000/2000 and size 7329/2671. Five arms base, H1, H2(P), raw both, normalized H1/log2(n), H2(P)/log2(n), fixed-partition compression (H1-H2(P))/H1. Normalization is a deterministic transformation of existing features, not new independent information. MAE in arm order:
grouped diameter 1.07336656,1.08132874,1.06426358,1.06841899,.99402138;
grouped spectral .17720354,.17479741,.17699013,.17553051,.16479743;
size diameter 1.31421631,1.30082629,1.33556111,1.30849937,1.19261487;
size spectral 1.13921379,1.10890840,1.14215988,1.11810031,1.07299897.
Normalized MAE gains vs baseline 7.39%,7.00%,9.25%,5.81%. R2 not uniformly improved (size spectral H1 only .93394 vs normalized .93275). Spearman with n,m: H1 .971171,.715528; H2 .600246,.957257; normalized H1 .270246,.574966; normalized H2 .242634,.825168; compression -.233491,-.813152. Original command timed out after 17 printed results; preserved them verbatim and ran remaining 3 with explicit filters; full 20-row CSV reconstructed from output and tail CSV, uniqueness checked. Small spectral MAE differences vs E11; compare only within E21. Script updated to atomic per-fit output and optional filters; commit a354055c13846614d100329b0b17dc53e8acf08d, local/remote blob 939a76b257a074adcdcdef1324de1036f6b41325; syntax checked, filtered final three runs exercised. CSV entropy_feature_ablation.csv SHA256 d8dcbea230153d4c617179f8be49de9345de5663ef7ac13f13520977c9d08660 delivered user. Previously inspected corpus, exploratory, not confirmatory. No new GCN, graph generation or CI. No presentation/report development. Next: freeze independent normalized ablation on fresh seed corpus or ready appropriate licensed data, only if scientific need; direct citation topology score diagnostics and degree+coverage matched control if needed; strengthen resume schema/partition validation (not done). Do not select method on existing test outcomes or silently overwrite original results.

## E22 — Foundation status and completion criteria
Reviewed branch b5f4c6d8726105438466cedcb320df532923e4c7, current protocols, evidence register, benchmark/runner and vendored ECHO example. See graph_properties/COMPLETION_ROADMAP.md for authoritative next-action sequence (P0 hardening, P1 independent RF, P2 direct topology/degree coverage diagnostic, P3 CPU graph-level GNN, P4 release audit). 100k conditional; graph-level GNN recommended but instructor mandate unconfirmed. Existing ECHO example requires adaptation for metrics, scaling and loss; no graph-level GNN execution claimed. No new experiment, CI, report or slides. Earlier roadmap/status entries are historical; preserve evidence.

## E23 — Grade-first scope decision
User clarified the course grade is the goal, not research novelty. Updated AGENTS.md and COMPLETION_ROADMAP.md: existing 39 matched GCN runs, 10k corpus and E21 are default evidence; P1 independent RF test, degree+coverage extra training and full multi-seed graph-level GNN are conditional rather than compulsory. Prefer licensed reuse, published comparisons (identified as published) and smallest practical demonstration, particularly an ECHO-based graph-level GNN if it fills assignment scope. 100k remains conditional on instructor. No new experiments or CI; no slides. Next: minimal reproducibility fixes and determine whether a compact graph-level GNN demo adds meaningful assignment coverage.

## E24 — Lean execution order
Controlling grade-first plan appended to COMPLETION_ROADMAP.md: evidence reuse, targeted runtime hardening, compact ECHO-based graph-level GNN if feasible, no new active-learning training by default, freeze runnable release. 100k and fresh RF confirmation only if required. No training or CI in this planning step; no PowerPoint.
