# Instructor revision — frozen protocol (completed)

The historical E08/E13 and graph regression archives are unchanged. This revision
fixes CPU early-stopping checkpoint aliasing and uses separate explicit random streams; do not
pool historical runs with new ones. The old runner remains for historical reproduction,
but the corrected checkpoint code means exact old numerical results require the old
commit. New protocol: Cora-ML and CiteSeer, 42–46, 20 extra single-node labels, GCN
max 300 epochs, validation-loss early stopping (patience 50, min_delta .001).
Same initial oracle-balanced labels and masks within each seed. Explicit acquisition
streams are phase-separated; the original CPU code does not fully reseed the global
PyTorch RNG each phase, so complete model/dropout stream isolation is not established. Validation label cost is unchanged and must be disclosed.
Primary endpoint normalized macro-F1 AULC; final macro-F1 is co-reported;
accuracy/AULC secondary. Sample SD (n-1). Differences are full minus baseline
in percentage points, paired within dataset/seed. No universal superiority or significance claim; see the completed evidence report.

## Core (60 runs)
Random, degree_matched (degree of the same unweighted simple graph used by entropy),
structural_entropy, community_coverage (uniform among eligible nodes, no entropy
calculation), degree_coverage, structural_coverage. Same fixed greedy modularity
partition and least absolute labeled-count restriction for all coverage arms.
Argmax ties use first eligible node index. This is a fixed protocol, not GraphPart.

## Extended (90 additional runs; exploratory)
AGE, predictive entropy, sequential FeatProp adaptation, graph entropy variation,
SES-score coverage (fixed two-level unweighted score without the negative degree
self-term; Xie et al., ICLR 2025, Appendix G, not full SES), entropy-reduction
coverage (H1-H2 attribution), boundary-degree coverage, H1 coverage, 50% global
random / 50% structural coverage (pre-specified probability, not tuned).
The full study has 150 runs, 3150 fits; core is completed first. Existing original
Degree strategy is preserved for historical inspection. New matched degree is
computed from the same topology as the entropy arms. GraphPart full reproduction,
third dataset and synthetic CSBM sweeps are deferred until compatibility/compute
checks; do not present them as implemented or measured. No test-set tuning.

## Windows CMD (existing Python 3.11 CPU environment)
From repository root, clean tracked working tree:
```bat
git pull --ff-only
.venv\Scripts\python.exe -m unittest test_revision test_entropy_scores graph_properties.test_foundation
.venv\Scripts\python.exe run_revision.py --smoke
.venv\Scripts\python.exe run_revision.py --profile core --dry-run
.venv\Scripts\python.exe run_revision.py --profile all
```
For a shorter overnight campaign use --profile core. Later --profile all resumes
verified core runs in the same root. Smoke writes a separate folder. Default two
CPU threads, no GPU or W&B. Connect mains power and disable automatic sleep while
plugged in; keep terminal open. Actual duration is not known before real runs.

Each run has a log and verified completed.json; interrupted runs are moved to
_interrupted (not deleted), then restarted from the beginning of that run. Use
the exact same command, environment and checkout to resume. Never run two
instances against the same output directory. Changing epochs/budget/seed list,
threads, Python packages or Git revision requires a new --out. Source changes,
including documentation commits, intentionally invalidate the manifest to prevent
mixed protocols. Archive the original results separately. Logs are local.

Reports in results_matched_revision: summary.csv, per_seed.csv, learning_curves.csv,
ablation_summary.csv, ablation_per_seed.csv, timings.csv, protocol.json, per-dataset
plots (plots after planned runs finish). CSV reports update after every verified run;
complete=False means fewer than the planned seeds, not a final result. Timings
combine first-time structure preprocessing with acquisition; no separate
preprocessing claim. Per-run metrics PT includes loss history and actual/best
epochs. Final masks and all selected IDs are checked for matching initial labels,
validation/test splits, disjoint masks and no repeated queries. These checks do
not independently guarantee every aspect of a method implementation.

When sharing outputs, zip results_matched_revision after stopping/completing;
the folder is ignored by Git. Do not commit individual raw checkpoints or fabricate results. Keep the verified source ZIPs intact.


## Additional diagnostics and graph regression
The full runner writes topology_correlations.csv and selected_node_profiles.csv
using the actual simple graph and acquired IDs. Diagnostics do not access unknown
labels and do not influence acquisition. Each structural-coverage run includes
per-node degree, external degree, community, H1, H2 contribution, reduction and SES
style scores. Rank correlation is descriptive, not an independence test.

The optional graph-regression study uses the archived 600-graph subset, 200
epochs, five seeds, and paired WL-grouped splits for each plain/entropy GCN pair.
The RF comparator is preserved; loss histories and MAE/R2 sample SD are exported.
No regeneration of 10,000 graphs is required.
```bat
.venv\Scripts\python.exe run_gnn_revision.py --dry-run
.venv\Scripts\python.exe run_gnn_revision.py
```
For a one-command Windows preflight and overnight AL run, use
`run_overnight.bat core` (or `run_overnight.bat all`). It exits on a failed
unit test or smoke run instead of spending the night on invalid results.

## Completed result set

[Current five-seed results and audit](../../research_evidence/revision_2026_12_30/README.md). All 150 original runs and 10 regression runs are complete; 3 interrupted timings have been remeasured and 360 model-free benchmark records inspected. Do not rerun the old output folders against a newer Git commit.
