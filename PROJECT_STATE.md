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
