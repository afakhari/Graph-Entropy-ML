# Main article and supplementary experimental results

**Structural Entropy for Active Node Selection: Disentangling Degree, Community Coverage, and Label Informativeness** — revised research narrative and extended analysis (31 pages, 25 tables, 17 figures, 29 references). The companion supplementary document is unchanged. The previous revision is preserved at commit `8c6d6ca877fdcf2faabae38bc3916b403be17e29`.

- `main.tex`: article source; `article.pdf`: compiled article in the repository.
- `supplementary.tex`: companion source.
- `figures/`: vector PDF figures.
- `extended_evidence/`: 19 CSVs containing new descriptive analyses and the graph-structure metadata used for regression stratification.
- `analyze_extended.py`, `plot_extended.py`: reproduce the secondary analyses and two new figures without fitting models.

Build with `latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex` (and similarly for `supplementary.tex`). For Overleaf, upload the source ZIP and choose pdfLaTeX. No training or bibliography build is required.

To regenerate the extended analyses, first run the repository's `paper/preparation/derive_preparation.py --archives ARCHIVE_DIRECTORY --out PREPARED_DIRECTORY` using the three original revision archives. Then run:

```sh
python analyze_extended.py --prepared PREPARED_DIRECTORY --curves LEARNING_CURVES_PER_SEED_CSV --out extended_evidence
python plot_extended.py
```

Use the audited `learning_curves_per_seed.csv` from the revision evidence. The included 600-graph structure table was extracted from the pinned original corpus. Alternatively specify `--corpus-zip` with `research_evidence/raw/property_results_10000.zip`. Python analysis requires numpy, pandas, scipy and matplotlib. The article's inference remains paired and descriptive; the new analyses reuse recorded experiments, not new independent observations. See `REVISION_REVIEW.md` for the editorial and verification record.
