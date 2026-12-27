# Graph entropy — English research article

**Analysis and Evaluation of Graph Entropy in Structural Property Prediction and Active Node Selection Using Machine Learning and Graph Neural Networks**

Amirali Fakhari — Iran University of Science and Technology. Instructor: Dr. Alaeian.

## Build and edit
- `main.tex` is the article entry point; `sections/manuscript.tex` contains the complete manuscript.
- `metadata.tex` records the supplied author details. `layout.tex` defines the article style.
- `references.bib` contains the cited literature. `generated/` contains ready-to-use TeX tables and vector plots from audited CSVs in `data/`.
- Compile locally: `latexmk -lualatex -interaction=nonstopmode -halt-on-error main.tex`.
- On Overleaf, upload the source ZIP, select `main.tex` as the main document and LuaLaTeX as compiler. No Python execution is needed. The article was compiled locally with LuaLaTeX and Biber; Overleaf was not tested.
- Optional regeneration: `python prepare_assets.py`. The script reads only the archived CSVs and does not train models.

The preview document is a historical layout specimen, not the manuscript. Full experimental evidence remains in the research branch of the project GitHub repository, including `research_evidence/raw` and `full_tables`. The paper uses the verified existing experiments. `WRITING_PLAN.md`, `SOURCE_LEDGER.md` and `APPENDIX_EVIDENCE.md` are internal preparation documents and are not part of the compiled paper.
