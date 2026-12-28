# Source ledger (checked 2026-12-27)
Core BibLaTeX library is in references.bib. The literature claims below are deliberately narrower than a full literature review. Check full texts for any detailed algorithm or numerical claim beyond this ledger. Some publisher pages were inaccessible; alternative author/repository/index records were checked. No downloaded external data are required for the article.

| Key | Source checked | Safe role in manuscript |
|---|---|---|
| shannon1948 | https://onlinelibrary.wiley.com/doi/10.1002/j.1538-7305.1948.tb01338.x | Shannon entropy definition; July installment |
| li2016structural | https://ieeexplore.ieee.org/document/7456290/ ; https://dblp1.uni-trier.de/db/journals/tit/tit62.html | H1/H2 structural coding, minimized entropy vs fixed partition; IEEE abstract/index; direct full text not accessible in this pass |
| li2016resistance | https://www.nature.com/articles/srep26810 | Difference and normalized resistance based on optimized H2; publisher search extract, full page blocked |
| clauset2004 | https://journals.aps.org/pre/abstract/10.1103/PhysRevE.70.066111 | Greedy modularity community detection |
| breiman2001 | https://dblp.org/rec/journals/ml/Breiman01.html ; https://mlanthology.org/mlj/2001/breiman2001mlj-random/ | RF methodology; publisher URL blocked, metadata cross-checked |
| kipf2017 | https://arxiv.org/abs/1609.02907 | GCN propagation; ICLR 2017 |
| palowitch2022 | https://research.google/pubs/graphworld-fake-graphs-bring-real-insights-for-gnns/ | Synthetic benchmark motivation, KDD 2022; only ER component adapted |
| miglior2026 | https://proceedings.iclr.cc/paper_files/paper/2026/hash/cae9ccf5c37be63bf509fc3fadda6363-Abstract-Conference.html ; https://github.com/Graph-ECHO-Benchmark/ECHO | ICLR 2026, diameter and long-range tasks; official leaderboard dated 2025-12-23: GCN 3.832+/-0.262, GCNII 2.005+/-0.093, GIN 1.630+/-0.161, GRIT 1.014+/-0.046 MAE, ECHO-Synth. Different data and protocol. Local adaptation is not ECHO benchmark reproduction. |
| cotta2021 | https://proceedings.neurips.cc/paper/2021/hash/0d8080853a54f8985276b0130266a657-Abstract.html ; https://arxiv.org/abs/2110.00577 | Graph property prediction and expressive limits; no unverified table values |
| garg2020 | https://proceedings.mlr.press/v119/garg20c.html | Local message passing representational limits; explanatory hypothesis not proof of our error mechanism |
| madhawa2020 | https://www.mdpi.com/1099-4300/22/10/1164 | Kaushalya Madhawa and Tsuyoshi Murata; Table 3 GCN CiteSeer final macro-F1 (%), 40 acquisitions/30 runs, Random 58.4+/-6.9, Entropy 60.1+/-8.1, Degree 53.8+/-4.3, AGE 61.5+/-3.7. Predictive entropy, no validation labels. Not comparable directly with our AULC or different splits/budget. |
| fuchsgruber2024 | https://proceedings.mlr.press/v235/fuchsgruber24a.html | Original framework; ICML 2024, 14275–14307 |
| cai2017 | https://arxiv.org/abs/1705.05085 | AGE centrality, uncertainty, representation criteria; cited as technical report |
| wu2019 | https://arxiv.org/abs/1910.07567 | FeatProp K-medoids; local sequential single medoid not original batch algorithm |
| ma2023 | https://arxiv.org/abs/2201.09391 | TMLR accepted 2023; disjoint partitions and representative selection, not our exact method |
| xie2025 | https://proceedings.iclr.cc/paper_files/paper/2025/hash/92ce40962b4098f7bf6eed33128fc606-Abstract-Conference.html | SES similarity graphs, Shapley and blue-noise; not fixed-partition additive node scores |
| platonov2023 | https://papers.neurips.cc/paper_files/paper/2023/hash/01b681025fdbda8e935a66cc5bb6e9de-Abstract-Conference.html | Adjusted homophily and LI, distinct from marginal label entropy |

Additional supporting sources for later citations, verify full bibliographic metadata before adding: NetworkX https://networkx.org/documentation/networkx-2.5/citing.html ; scikit-learn https://www.jmlr.org/papers/v12/pedregosa11a.html ; PyG https://arxiv.org/abs/1903.02428 ; ER https://publi.math.unideb.hu/paper/2769 ; WS https://www.nature.com/articles/30918 ; SBM https://www.sciencedirect.com/science/article/pii/0378873383900217 ; geometric https://academic.oup.com/book/9064. Other historical leads (SEP, SE-GSL, SMOL, GRAIN, FICOM, etc.) remain in the project evidence register. Do not invent reproduction claims or cite quantitative results until their original tables and protocols are verified. No complete bibliography of every investigated paper has been claimed.
