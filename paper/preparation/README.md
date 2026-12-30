# Comprehensive manuscript preparation — 30 December 2026

**Status: pre-writing review; not a replacement manuscript.** The extended manuscript in ../sections/manuscript.tex (331 source lines), its instructor_revision.tex (90 lines), and the compact submission.tex have been reviewed. Preserve both source versions. The next article must integrate the five-seed study into the main methodology and results, retain all scientifically useful historical RF, mathematical, label-placement and numerical verification evidence, and move superseded protocol-specific tables to explicitly labeled historical appendices rather than pooling results. No arbitrary page cap.

- [Reviewer findings and required fixes](REVIEW.md)
- [Literature and contribution boundaries](LITERATURE.md)
- [Post-hoc findings and figures](POSTHOC.md)
- [Detailed manuscript blueprint and asset map](BLUEPRINT.md)
- [Reproducible analysis and figure generator](derive_preparation.py)

## Verification completed
The three original author-provided ZIPs were reopened, CRC checked and matched to the existing SHA-256 manifest. The original analysis was rerun; 150 AL runs, 3,150 fits, 270,500 actual epochs, 30 graph-regression model/target/seed measurements, three exact timing reproductions and 360 eligible timing repeats were independently re-aggregated. All 150 archived Hydra configurations were checked for the specified classifier, 300-epoch cap, early stopping, data settings, initial label policy and acquisition budget. The supplementary script additionally reconstructed integer acquired-label counts, confirmed the saved entropy convention, matched early-stopping accepted epochs to the min_delta rule, verified graph-score identities on the 10 diagnostic files and compared graph-level prediction errors on matched test IDs. The eight initial plots were refined and three additional figures produced (11 figures total, including one didactic example).

To regenerate the new tables and PDF/PNG figures locally without fitting models, place the same three original ZIPs in one directory, install the existing scientific Python environment (torch, pandas, NumPy, SciPy, matplotlib), and run:

```bat
.venv\Scripts\python.exe paper\preparation\derive_preparation.py --archives . --out prewriting_review
```

Use the trusted source archives only; do not use Python -O. The script was executed on the actual supplied ZIPs. The complete derived CSVs and figure binaries are delivered separately in the preparation package, not claimed to be committed. [Original archive hashes](../../research_evidence/revision_2026_12_30/source_archives.json).

The existing classification and regression protocols are sufficient for the instructor's requested revision, conditional on their limitations. No new training was performed, no original results overwritten, and no final article drafted or compiled here. Additional experiments would be appropriate only for stronger claims such as publication-level generalization, phase-isolated CPU causality, comparison to full GraphPart/SES, or an equal-capacity graph-regression ablation; they are not prerequisites for honestly reporting the current course study.
