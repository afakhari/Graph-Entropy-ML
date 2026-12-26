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
