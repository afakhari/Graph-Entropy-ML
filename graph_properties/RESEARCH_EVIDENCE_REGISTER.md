# Research evidence register — 2026-12-26
Living index for the final Persian report and presentation. Preserve negative results and abandoned alternatives. Status: verified project evidence, published-only, investigated, or pending. Bibliographic metadata and published numerical claims must be checked against original papers before final submission.

## Experiment register
| ID | Experiment | Evidence / result | Limitation |
|---|---|---|---|
| E01 | Original Cora-ML, 5 methods x 3 seeds, 20 queries | results_full.zip; EXISTING_RESULTS.md; random best | legacy micro F1, balanced initial oracle |
| E02 | 120 graph RF ablation | run 51920405420 artifact 17901392343; diameter MAE 3.538673 vs 3.107920; spectral 1.816422 vs 1.889894 | pilot |
| E03 | 1000 graph RF family holdout | run 51922341129 artifact 17902056381; diameter 2.836761 vs 2.718919; spectral 1.583447 vs 1.634350 | pilot, no isomorphism grouping |
| E04 | Fixed split, size holdout, learning curve | PILOT_EVALUATION.md; fixed diameter MAE 1.263512 vs 1.155904; size 1.216407 vs 1.332034 | exploratory |
| E05 | Classical Two-Sweep comparison | PILOT_EVALUATION.md; MAE .165 on same 200 test graphs | no comparable full runtime |
| E06 | Controlled SBM label swaps | artifact 17901392343; 30 seeds, 450 records; global entropy fixed, LI declines | no classification |
| E07 | Five-method integration smoke | run 51923511013 artifact 17903135222; PROJECT_STATE.md | 1 seed, 5 epochs, 2 queries; not superiority evidence |
| E08 | Seven-method matched benchmark | run 51924257240; pending final artifacts | no result claim until verified |
| E09 | Earlier independent CPU prototype | prior chat / graph_research_cpu.zip if recovered | separate exploratory prototype; do not merge with primary benchmark |

## Literature and repository register
| Reference / source | Relevance and decision |
|---|---|
| UQ for Active Learning on Graphs (ICML 2024), https://github.com/dfuchsgruber/uq-for-al-on-graphs | reused framework; random is essential baseline |
| AGE, https://arxiv.org/abs/1705.05085 | existing implementation; entropy, centrality, representativeness; not exact reproduction |
| Active Learning for Node Classification: An Evaluation, https://doi.org/10.3390/e22101164 | published comparison; verify table before quoting |
| GraphPart, https://arxiv.org/abs/2201.09391 | representative community selection; conceptual inspiration |
| SES, https://github.com/thu-vis/SE-based_sample_selection | structural entropy sample attribution; different task/domain; no direct reproduction |
| Structural information theory, https://doi.org/10.1109/TIT.2016.2555904 | H1/H2 theoretical basis |
| SE-GSL, https://github.com/RingBDStack/SE-GSL | coding-tree/structural entropy alternative; not integrated |
| GraphWorld, https://github.com/google-research/graphworld | licensed ER generator adaptation |
| GraphWorld follow-up, https://arxiv.org/abs/2307.08881 | degree distribution and homophily |
| ECHO, https://github.com/Graph-ECHO-Benchmark/ECHO | official MIT loader/example vendored; dataset license and execution pending |
| k-Reconstruction GNNs, NeurIPS 2021 | diameter/spectral prediction; published-only |
| Generalization and Representational Limits of GNNs, https://proceedings.mlr.press/v119/garg20c/garg20c.pdf | theoretical limitations |
| Label Informativeness, https://arxiv.org/abs/2209.06177 | distinction between marginal entropy and edge-label dependence |
| SMOL, https://github.com/leotrs/smol | investigated; bulk access and data license unresolved; deferred |
| McKay graph collection, https://users.cecs.anu.edu.au/~bdm/data/graphs.html | potential independent small-graph test |
| GRAIN, https://github.com/zwt233/Grain; FeatProp, https://github.com/CrickWu/active_graph; ALG, https://github.com/zwt233/ALG | alternatives investigated, not integrated |
| FICOM, https://doi.org/10.1007/s00778-024-00870-z | diversity and representative selection |
| Entropy node ranking, https://doi.org/10.3390/e25060941 | node importance, not direct active learning evidence |
| Variance minimization, https://proceedings.mlr.press/v22/ji12.html; S2, https://proceedings.mlr.press/v40/Dasarathy15.html | alternative graph active learning approaches |
| GeMax, https://github.com/MathAdventurer/GeMax; DiffusAL; SEGSL4NC; SONAR; Better with Less; GEM; PPR-CUS | previously investigated leads; recover exact bibliographic records and verify relevance before citing |

## Presentation requirements
Include research questions, literature comparison and reuse provenance, chronology of experiments, negative findings, design rationale for structural coverage, matched ablation, limitations, and reproducibility instructions. Main slides summarize decisive evidence; appendix includes full experiment tables, protocols, source references and rejected alternatives. Never present smoke tests or published results as full local reproduction. Preserve raw archives separately from GitHub Actions expiry; maintain artifact IDs, hashes, configurations, seeds and code revisions. For each new experiment append date, question, protocol, source, outcome, limitations and decision. No new CI without explicit permission.

## Archive audit and backup — 2026-12-26
All five original ZIP archives checked directly, CRC passed. Backup graph_research_evidence_backup.zip (18,791,361 bytes) delivered to user for local preservation; contains original unchanged archives and manifest.json with SHA256, size and entry counts. Not committed to GitHub. Original results_full.zip SHA256 635c0a0a72fa3b06efbdb1340ea389e719e9533e3c94a6bb85a7fbc5057b64ce (181 entries). Independent prototype SHA256 8c65153f027c5a9198cbd4069579ee310c6f63b3854108bf65d5ac1331d059cc (10 entries). E01 local graph entropy final accuracy .635119, sample SD .138336, normalized AULC .564286. E07 accuracy AULC random .295982, AGE .289286, community .279911, structural .249107, combined .340179; macro F1 AULC respectively .218716, .169014, .189307, .154411, .238073. Verified directly from summary_final_auc.csv. E08 seed42 training ongoing, 43/44 queued, no artifacts yet. No new CI or training initiated.

## E10 — 10,000 graph local extension (2026-12-26)
User CMD output: restored 1000 pilot rows, generated 9000 more, 317.820 seconds generation/resume, four unit tests passed in 1.182 s. Windows Python 3.11, networkx 3.6.1, numpy 1.26.4, scipy 1.17.1, sklearn 1.4.2. graphs.csv 5,067,239 bytes; prediction.csv 1068 bytes. LOFO family order ER, BA, WS, SBM, tree, geometric. Diameter baseline [0.8211511496402019,2.66706001151862,5.672305172498633,0.6618417705347819,2.92645533718538,3.8697650820790077], entropy [0.8306174519064441,1.9815291218313111,5.552590993345342,0.6725313699886285,2.9201095795461045,3.6919470764496274]; spectral baseline [0.8586794038839533,4.951822938392379,0.4330748992592479,0.5757915893576226,0.07869908919071339,1.3559260368147352], entropy [0.8223415132696036,5.014457474469086,0.4262260746757144,0.567253221735369,0.08006727206761287,1.495399577523588]. Mean family MAE diameter 2.769763087242771 vs 2.6082209321779097, spectral 1.3756656594831087 vs 1.4009575222901622. Source: user pasted CMD output, raw property_results_10000.zip created locally but not uploaded yet; audit pending. No new CI. Mixed environment provenance for first 1000 vs remaining 9000; verify before final corpus. Exploratory, not significance evidence.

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

## Literature follow-up: representation and classical baselines
Verified GraphPart https://sled.eecs.umich.edu/publication/ma-2023-tmlr-active/ ; SPA https://arxiv.org/abs/2312.04307 (SCAN + PageRank); FICOM https://doi.org/10.1007/s00778-024-00870-z (PPR influence + feature diversity, submodular objective); PPR-CUS https://doi.org/10.1109/ICCWAMTIP72078.2026.11769204 (predictive entropy + PPR coverage); Madhawa and Murata https://doi.org/10.3390/e22101164 (12 graphs, no universally best acquisition); Magnien et al https://arxiv.org/abs/0904.2728 (BFS diameter bounds); Garg et al https://proceedings.mlr.press/v119/garg20c.html (local GNN expressivity limits). Inspected existing feat_prop.py: single KMedoids(n_clusters=1) on train pool, no explicit diversity from labeled set; not original batch FeatProp reproduction. Existing degree and CiteSeer configs available. Prefer frozen independent CiteSeer comparison random, degree, feat_prop (existing sequential adaptation), structural coverage; add representative coverage only with paired nonentropy ablation and predeclared rule. No new training or CI; no external source copied.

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
