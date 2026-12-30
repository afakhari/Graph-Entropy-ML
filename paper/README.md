# Submission article — current five-seed results

**Primary submission entry point: [submission.tex](submission.tex).** The new, self-contained seven-page article foregrounds the completed instructor revision and includes full classification tables, paired contrasts, theory, graph regression, convergence, timing, limitations and attribution. It was compiled with pdfLaTeX and visually checked page by page; the checked PDF was delivered separately to the author. Exact artifact hashes are in [the delivery manifest](../docs/research/SUBMISSION_MANIFEST.json).

Build from this directory with:

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error submission.tex
```

On Overleaf, upload only submission.tex, choose pdfLaTeX, and select it as the main document. No external figures, datasets, Python or Biber are needed. The source includes all appendix tables.

The longer historical article and extended derivations remain available through main.tex, described below. Do not confuse its historical three-seed tables with the controlling [five-seed evidence](../research_evidence/revision_2026_12_30/README.md).

--- 

# Graph entropy — English research article (five-seed instructor revision)

**Analysis and Evaluation of Graph Entropy in Structural Property Prediction and Active Node Selection Using Machine Learning and Graph Neural Networks**

Amirali Fakhari — Iran University of Science and Technology. Instructor: Dr. Alaeian.

## Build and edit
- `main.tex` is the article entry point; `sections/manuscript.tex` contains the complete manuscript.
- `metadata.tex` records the supplied author details. `layout.tex` defines the article style.
- `references.bib` contains the cited literature. `generated/` contains ready-to-use TeX tables and vector plots from audited CSVs and archived predictions.
- Compile locally: `latexmk -lualatex -interaction=nonstopmode -halt-on-error main.tex`.
- On Overleaf, upload the source ZIP, select `main.tex` as the main document and LuaLaTeX as compiler. No Python execution is needed. The article was compiled locally with LuaLaTeX and Biber; Overleaf was not tested.
- Optional regeneration: `python prepare_assets.py` (standard library) and `python review_assets.py` (NumPy, SciPy, NetworkX). The second script reads the two verified ZIP archives in `../research_evidence/raw` by default, or accepts `--raw DIRECTORY`. It does not fit models. The source ZIP contains the generated assets and does not require the raw archives for compilation.

Full experimental evidence is included in the main branch under `research_evidence/`; the original research branch is preserved. The E36 revision incorporates the E35 peer review: contribution framing, paired acquisition contrasts, entropy feature relationships, paired GCN errors, historical objective, dataset provenance, scientific figures and typography. Internal peer review and writing drafts are retained in the [historical snapshot](https://github.com/afakhari/Graph-Entropy-ML/tree/65d0c6cc179357a3309148c8b8816c93f9c8ef9b), not the current manuscript directory. No new model training was performed.

## Current empirical revision

The abstract, conclusion and separate five-seed results section now incorporate the completed instructor revision. Historical E36 experiments are labeled as historical, not pooled. See [the controlling evidence tables](../research_evidence/revision_2026_12_30/README.md). The new LaTeX source has not been compiled in the analysis environment; the earlier successful compilation applies to E36 only.
