# Persian defense presentation

The existing **14-slide Persian deck with speaker notes** is produced by [build_graph_entropy_defense.py](build_graph_entropy_defense.py), based on the same five-seed [article](../paper/comprehensive/article.pdf) and [results](../research_evidence/revision_2026_12_30/README.md). The deck predates the comprehensive manuscript and does not yet include all its additional exploratory analyses. The editable PowerPoint and rendered PDF were reviewed and delivered separately; their hashes are listed in the [submission manifest](../docs/research/SUBMISSION_MANIFEST.json).

From the repository root:
```sh
python -m pip install python-pptx
python presentation/build_graph_entropy_defense.py
```
The script saves the deck beside itself. Noto Sans Arabic and Aptos are used; install the appropriate fonts locally.

For NotebookLM, use the [current source guide](notebooklm/README.md) and [current Persian brief](notebooklm/final_revision_brief_FA.md). The [historical E36 resources](notebooklm/legacy_e36/README.md) are separate and must not be mixed into the final presentation.
