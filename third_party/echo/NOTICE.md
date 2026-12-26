# ECHO reference implementation
Source: https://github.com/Graph-ECHO-Benchmark/ECHO
Paper: https://openreview.net/forum?id=DgkWFPZMPp (ICLR 2026).
MIT license included. Files copied unchanged:
- LICENSE: blob 3928e65c8d3b44ab61168eacbd9856f2250779ee
- PyG_implementation/ECHOBenchmarkDataset.py: blob 113ae6586bd17c5dd4675586068bcb138021a96f
- PyG_implementation/README.md: blob c3b01a7dcb7d316da7c9b9c48e9ce1bc9d074135
- PyG_implementation/echo_benchmark_example.py: blob 3701f84f57e7cc3d042e1b1a063a58f1fc5d5a7c

Run from repository root (not yet verified locally):
python -m third_party.echo.PyG_implementation.echo_benchmark_example --task diam --epochs 20

The upstream example uses a relative import, hence module invocation. It is a minimal GCN example, not the GRIT implementation or an exact reproduction of published hyperparameters. Dataset license must be checked separately before redistribution.

## Published reference results (not our experiments)
Official README leaderboard dated 2025-12-23, ECHO-Synth diameter MAE:
GRIT 1.014 +/- 0.046
SWAN 1.121 +/- 0.070
A-DGN 1.151 +/- 0.038
DRew 1.243 +/- 0.047
PH-DGN 1.627 +/- 0.398
GIN 1.630 +/- 0.161
GCNII 2.005 +/- 0.093
GPS 2.160 +/- 0.098
GraphCON 2.969 +/- 0.189
GCN 3.832 +/- 0.262

Compare new models on the same official splits before claiming relative performance. Do not mix literature results with locally measured results.
