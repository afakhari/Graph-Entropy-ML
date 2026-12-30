# Full-precision evidence tables

These are the authoritative numerical tables for the completed revision, transferred as CSV text. The parent [report](../README.md) provides definitions, interpretations and qualifications; the [source archive manifest](../source_archives.json) identifies the original ZIPs.

| Topic | Files |
|---|---|
| Classification performance | [150 seed records](active_per_seed.csv), [summary](performance_summary.csv) |
| Learning curves | [6,300 seed-level points](learning_curves_per_seed.csv), [summary curves](learning_curves.csv) |
| Controlled ablations | [Paired contrasts](paired_contrasts.csv), [factorial contrasts](factorial_contrasts.csv) |
| Graph regression | [Seed results](regression_per_seed.csv), [paired effects](regression_paired.csv), [convergence](regression_convergence.csv) |
| Selected-node behavior | [Profiles](selected_node_profiles.csv), [score correlations](topology_correlations.csv) |
| Timing | [Three-run comparison](timing_comparison.csv), [screened summary](timing_summary_screened_plus_reruns.csv), [performance reproduction](performance_reproduction.csv) |
| Selection benchmark | [360 repeat records](selection_timing_per_repeat.csv), [summary](selection_timing_summary.csv) |

Parent-level rounded CSVs remain available for compact display and the existing verification script. The original experiments and timing reruns remain separate. No values were changed during repository organization.
