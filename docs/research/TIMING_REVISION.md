# Timing-only follow-up (no replacement of performance data)

The original 150 runs remain read-only. The user confirmed Windows sleep.
Flagged wall-time records: CiteSeer community_coverage seed 43,
CiteSeer hybrid_coverage seed 42, Cora-ML degree_matched seed 46.
Their original classification curves are retained. A timing rerun is eligible
only if original split/initial labels, exact acquisition order, all epoch counts,
best epochs, and both full metric curves agree (absolute tolerance 1e-8) and
the Windows sleep estimate is at most 2 seconds. Otherwise the timing remains
excluded, with the rerun and reason preserved. Do not interpret a failed
reproduction as proof that sleep altered the original predictions.

## Windows CMD, original repository and .venv

    git switch main
    git pull --ff-only origin main
    run_timing_revision.bat --dry-run
    run_timing_revision.bat

The wrapper verifies original file hashes, full coverage of the 150 runs,
original Python and recorded dependency versions, and absence of differences in
the experimental source/config from the original commit. Only three full
training runs are repeated. No original files are overwritten. New output
is results_matched_timing_revision, already ignored by the Git pattern
results_matched*/. Resume by repeating the command with the same environment.
Failed or nonmatching attempts are preserved under _attempts when rerun.

Connect mains power, keep the lid open and avoid heavy workloads. The wrapper
requests ES_SYSTEM_REQUIRED for the entire session and releases it afterwards;
this prevents idle system sleep, not explicit/manual sleep, shutdown or critical
battery actions. GetTickCount64 minus QueryUnbiasedInterruptTime differences
estimate suspended time. Do not subtract this estimate from measured times
or claim exact CPU work based on wall time. On non-Windows systems, sleep
eligibility is intentionally not certified. The old 147 unflagged records are
screened but not certified sleep-free; short pauses may still exist.

The independent benchmark runs the actual 12 model-free acquisition strategies,
on the original split, initial labels and query budget; three repetitions per
dataset/seed/method, with shuffled order and fresh strategy caches. It checks
each acquired sequence against the original. Time is measured around acquire(),
including phase RNG setup and first graph preprocessing, but excluding
dataset loading, GCN initialization, fitting and pool updates. Both wall-clock
and process CPU time are reported. A lazy cache-build round is distinguished
from remaining rounds; for non-caching methods the first query is separated.
AGE, predictive entropy and FeatProp are not included: the existing config
requests a model prediction. This benchmark cannot rank the end-to-end cost
of all 15 strategies. CPU time includes multiple threads, and is not elapsed
time. Repeated measurements are summarized as medians within each seed, then
mean/sample SD and median across seeds.

Scope: the original code is frozen. The phase_generator implementation
seeds an explicit CPU generator and NumPy/Python, but manual_seed only resets
the global PyTorch RNG inside a CUDA-available branch. Thus the original
CPU experiments do not fully isolate global PyTorch model/dropout streams
by phase, even though the experiment initializes the global RNG and matches
the data splits/initial labels. Do not claim fully independent training streams.
This limitation is not caused by sleep; changing it would create a new protocol.
The timing reruns deliberately preserve the exact original implementation.
A separate prospectively corrected study would be required to isolate that
remaining source of randomness.

Outputs: timing_comparison.csv, performance_reproduction.csv,
timing_summary_screened_plus_reruns.csv, selection_timing_per_repeat.csv,
selection_timing_summary.csv, timing_protocol.json, three raw rerun directories.
The original performance results remain the sole primary analysis.

For only the three full reruns: run_timing_revision.bat --skip-benchmark
For the benchmark alone later: run_timing_revision.bat --benchmark-only
Use the same --repeats and output directory. No benchmark run modifies the
original result directory. Do not run concurrent processes against the same
timing output folder.
