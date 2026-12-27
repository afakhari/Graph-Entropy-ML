# Research evidence — Graph Entropy & Machine Learning
As of 2026-12-27 (E28), the experimental scope is complete for the grade-first plan, subject to instructor requirements. Do not retrain by default. See [Persian project guide](../README_FA.md), [state](../PROJECT_STATE.md), [evidence register](../graph_properties/RESEARCH_EVIDENCE_REGISTER.md), [literature](../graph_properties/LITERATURE_EVIDENCE.md) and [roadmap](../graph_properties/COMPLETION_ROADMAP.md).

## Results visible in Git
- [Core results](CORE_RESULTS.md): concise, rounded summary of local experiments; published comparisons are in the separate literature document.
- [GNN comparison](tables/gnn_entropy_comparison.csv): overall and per-family metrics E28 (decimal scale, relative reduction in percent).
- [RF entropy ablation](tables/entropy_feature_ablation.csv): E21, 20 fits, exploratory.
These tables are text copies of measured results. Original files with exact byte-level hashes are listed separately in the import manifest.

## Raw evidence layout
The binary and full-table import is a separate step. **Do not assume the archives are in Git until the verifier passes and the upload commit is present on the remote.**
- raw/graph_evidence_complete.zip: original E01–E14 evidence including Cora and CiteSeer metrics/checkpoints, 10k graph corpus, old pilot artifacts and audit scripts.
- raw/gnn_final_evidence.zip: both E26/E28 model archives, raw predictions, split IDs, configurations, comparison, audit code, and E20/E21 supplement.
- raw/property_results_10000.zip: standalone copy of the original 10k graph corpus (also inside comprehensive evidence, retained for convenient loading).
- full_tables/: exact CSV copies, including all 39 matched seed records, learning curves and mathematical audits.
- audit/audit_gnn_entropy.py: independent PyTorch reconstruction audit, original historical script, retains /mnt/data paths; adapt paths for local rerun or use the original mounted evidence environment. No claim that this script is a cross-platform CLI.

The user-side import package github_evidence_upload.zip contains those 16 paths, no code changes or virtual environment. Manifest: [archive_manifest.json](archive_manifest.json). Use [import_evidence.py](../import_evidence.py) to import without overwriting conflicting bytes, verify SHA256, validate ZIP CRCs, and report missing files. Then commit ONLY the evidence paths on research/graph-properties. No CI needed. Keep main unchanged; no stale presentation drafts in the technical package. For loading trusted local weights, prefer weights_only=True where supported. Do not expose citation-graph raw datasets or third-party files beyond applicable licenses; archives are existing project research outputs, intended for the private repository.
