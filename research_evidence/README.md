# Research evidence

## Current five-seed revision

[**Final numerical report**](revision_2026_12_30/README.md) is the primary result set: 150 classification runs, 10 graph-regression runs, three timing reruns and 360 selection measurements.

- [Full-precision tables](revision_2026_12_30/full_precision/README.md): seed-level measurements, learning curves, comparisons and timing.
- [Source archive manifest](revision_2026_12_30/source_archives.json): identifies the three original ZIPs retained by the author.
- [Verification script](revision_2026_12_30/verify_revision_archives.py): verifies original archives and regenerates primary tables without training.

The new binary ZIPs are not hosted in this repository; the derived numerical data are. The original archives should be retained unchanged.

## Historical corpus and experiments

[CORE_RESULTS.md](CORE_RESULTS.md), [tables/](tables/), [full_tables/](full_tables/), [audit/](audit/) and [raw/](raw/) describe the earlier studies. The historical raw archive import was verified in commit [22cd33f](https://github.com/afakhari/Graph-Entropy-ML/commit/22cd33ff552799215c81e880460859cefc7bc1b9). The [historical archive manifest](archive_manifest.json) and [import_evidence.py](../import_evidence.py) verify those files. The standalone 10,000-graph corpus at `raw/property_results_10000.zip` remains an input to the current regression runner; do not remove it.

The historical archives contain earlier model checkpoints and experiments; they are not replacements for the new source ZIPs. Original file paths are kept to preserve evidence and reproduction dependencies.
