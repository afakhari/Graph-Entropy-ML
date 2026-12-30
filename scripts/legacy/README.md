# Legacy experiment entry points

These three scripts belong to earlier protocols and are not the five-seed submission runners.

| Script | Purpose |
|---|---|
| `run.bat` | Original five-method Cora-ML experiment |
| `run_matched_local.py` | Earlier 100-epoch matched experiment |
| `recover_final_metrics.py` | Recovery of final metrics from earlier deterministic GCN checkpoints |

They were moved out of the repository root for clarity. Launcher paths were adjusted to find the project root. For exact historical numerical reproduction, check out the original experiment commit and its matching environment; running legacy scripts on the current code is not equivalent to the original protocol.

Current entry points remain in the repository root: `run_overnight.bat`, `run_revision.py`, `run_gnn_revision.py`, and `run_timing_revision.bat`. See [current protocol](../../docs/research/REVISION_PROTOCOL.md).
