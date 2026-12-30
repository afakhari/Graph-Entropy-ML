# Current evidence — five-seed instructor revision

The [30 December 2026 analysis](revision_2026_12_30/README.md) is the primary result set: 150 AL runs, 10 GCN regression fits, 3 timing reruns and 360 selection benchmarks. Its source manifest distinguishes archived local ZIPs from the committed derived tables. The section below describes earlier evidence only.

# Research evidence — Graph Entropy & Machine Learning
As of 2026-12-27 (E28), the experimental scope is complete for the grade-first plan, subject to instructor requirements. Do not retrain by default. See [Persian project guide](../README_FA.md), [evidence register](../docs/research/RESEARCH_EVIDENCE_REGISTER.md), [literature](../docs/research/LITERATURE_EVIDENCE.md) and [historical development snapshot](https://github.com/afakhari/Graph-Entropy-ML/tree/65d0c6cc179357a3309148c8b8816c93f9c8ef9b).

## Results visible in Git
- [Core results](CORE_RESULTS.md): concise, rounded summary of local experiments; published comparisons are in the separate literature document.
- [GNN comparison](tables/gnn_entropy_comparison.csv): overall and per-family metrics E28 (decimal scale, relative reduction in percent).
- [RF entropy ablation](tables/entropy_feature_ablation.csv): E21, 20 fits, exploratory.
These tables are text copies of measured results. Original files with exact byte-level hashes are listed separately in the import manifest.

## Raw evidence layout
**Archive import completed and verified (E30, 2026-12-27).** Commit 22cd33ff552799215c81e880460859cefc7bc1b9 contains all 16 manifest paths. The user-side SHA256/CRC check passed and all remote Git blob IDs and sizes exactly match the original transfer package.
- raw/graph_evidence_complete.zip: original E01–E14 evidence including Cora and CiteSeer metrics/checkpoints, 10k graph corpus, old pilot artifacts and audit scripts.
- raw/gnn_final_evidence.zip: both E26/E28 model archives, raw predictions, split IDs, configurations, comparison, audit code, and E20/E21 supplement.
- raw/property_results_10000.zip: standalone copy of the original 10k graph corpus (also inside comprehensive evidence, retained for convenient loading).
- full_tables/: exact CSV copies, including all 39 matched seed records, learning curves and mathematical audits.
- audit/audit_gnn_entropy.py: independent PyTorch reconstruction audit, original historical script, retains /mnt/data paths; adapt paths for local rerun or use the original mounted evidence environment. No claim that this script is a cross-platform CLI.

Manifest: [archive_manifest.json](archive_manifest.json). After cloning or pulling main, run `python import_evidence.py` from repository root to verify SHA256 and ZIP CRCs. The transfer package github_evidence_upload.zip is no longer required. [import_evidence.py](../import_evidence.py) can still import the original package without overwriting conflicting bytes if restoration is needed. No CI needed. The main branch now includes the research evidence; the original research branch remains preserved. For loading trusted local weights, prefer weights_only=True where supported. Do not expose citation-graph raw datasets or third-party files beyond applicable licenses; archives are existing project research outputs, intended for the private repository.
