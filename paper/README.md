# Article

## Final submission

[**submission.tex**](submission.tex) is the primary article: a self-contained seven-page English manuscript using the completed five-seed revision, including classification tables, controlled ablations, regression, timing and limitations. It was compiled with pdfLaTeX and visually reviewed. The compiled PDF was delivered separately; see [artifact hashes](../docs/research/SUBMISSION_MANIFEST.json).

From this directory:
```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error submission.tex
```

For Overleaf, upload only `submission.tex`, select it as the main document, and choose pdfLaTeX. No external figures, Python or Biber are required.

## Extended and historical manuscript

`main.tex` is a separate extended manuscript with the earlier three-seed classification and single-seed GCN results, mathematical derivations and a subsequent revision section. It is retained for research history, not the primary submission. Related files: `sections/`, `data/`, `generated/`, `references.bib`, `APPENDIX_EVIDENCE.md` and `SOURCE_LEDGER.md`.

The historical source uses LuaLaTeX/Biber; the extended post-revision version has not been compiled here. Historical assets can be regenerated using `prepare_assets.py` and `review_assets.py` against the earlier archives in `../research_evidence/raw`. See [current evidence](../research_evidence/revision_2026_12_30/README.md) for authoritative revised measurements.
