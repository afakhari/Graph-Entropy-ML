# Supplementary evidence for manuscript appendices

Use alongside WRITING_PLAN.md, SOURCE_LEDGER.md, the historical RESEARCH_EVIDENCE_REGISTER and the archived evidence. No new model training was performed for this preparation.

## Synthetic graph protocol (E10–E12, E21)

10,000 connected components of synthetic graphs, seed 42. For each graph index i, the generator uses random.Random((seed << 32) + i), original node count uniformly 30–100 inclusive, and cycles through the six families. ER: p uniform 0.04–0.25; BA: m uniformly 1–4; WS: k in {2,4,6,8}, rewiring probability uniform 0–1; SBM: two near-equal blocks, within/between probabilities 0.18/0.025; trees: Prüfer sequence; geometric: radius uniform 0.12–0.35. Largest connected component retained and relabeled. Density computed exactly; diameter via exact NetworkX bounds, spectral radius via scipy eigsh largest algebraic adjacency eigenvalue. Original corpus is not 100,000 graphs.

Family counts: ER, BA, WS, SBM each 1667; tree and geometric each 1666. Retained n range 5–100, mean 63.0976. Diameter 2–68, mean 8.9956; spectral radius approximately 1.7321–33.9394, mean 7.4438. H1 mean 5.7243; H2(P) mean 4.1323. RF: 60 trees, minimum leaf size 2, seed 42. E21 group split 8000/2000; size split n<=80 (7329) versus n>80 (2671).

### Earlier leave-one-family-out MAE (E10)

| Family | Diameter base | Diameter + H1/H2 | Spectral base | Spectral + H1/H2 |
|---|---:|---:|---:|---:|
| ER | .821151 | .830617 | .858679 | .822342 |
| BA | 2.667060 | 1.981529 | 4.951823 | 5.014457 |
| WS | 5.672305 | 5.552591 | .433075 | .426226 |
| SBM | .661842 | .672531 | .575792 | .567253 |
| Tree | 2.926455 | 2.920110 | .078699 | .080067 |
| Geometric | 3.869765 | 3.691947 | 1.355926 | 1.495400 |
| Unweighted mean over families | 2.769763 | 2.608221 | 1.375666 | 1.400958 |

Source: property_results_10000.zip / property_results/prediction.csv. E11 and E21 are separate fits; do not combine them. E12 timing excludes feature extraction for the prediction-only measurement; entropy features cost extra (11.563389 s separately measured), so no end-to-end speedup claim.

## Controlled label placement (E06)

30 independent SBM graphs of 100 nodes (two equal blocks). Fixed topology and class counts within each seed; swaps between blocks, k=round(25*fraction) per block. Three label-selection rules, 10 selected nodes, 450 total rows. Each metric of the entire graph is aggregated once per seed per condition. No classifier training.

| Swap parameter | Global label entropy (bits) | Edge homophily | Adjusted homophily | Label informativeness |
|---|---:|---:|---:|---:|
| 0 | 1.000000 | .875554 | .750754 | .459155 |
| .25 | 1.000000 | .718015 | .435580 | .143296 |
| .50 | 1.000000 | .591089 | .181528 | .025007 |
| .75 | 1.000000 | .508096 | .015343 | .001378 |
| 1 | 1.000000 | .489219 | -.022524 | .001566 |

The swap parameter is not the fraction of all nodes changed; those fractions are 0, .12, .24, .38, .50. Mean selected-label entropy over 150 seed/condition pairs: coverage .951055, random .927660, structural .918528 bits. Coverage here is the round-robin representative routine, not the production active-learning strategy. These descriptive results do not imply classifier accuracy.

Source: graph_evidence_complete.zip / github-actions-artifact-17901392343.zip / label_results.csv (all 450 rows checked).

## Citation-graph protocol (E08/E13/E14/E17)

Cora-ML LCC 2810 nodes, seven classes: 7 initial labels + 20 queries, final train 27, val/test 560 each, remaining pool 1663. CiteSeer LCC 1681 nodes, six classes: 6 initial + 20 queries, final train 26, val/test 333 each, remaining pool 989. Matched initial labels and validation/test/eligible pool masks per seed. GCN hidden 64, dropout 0.8, Adam learning rate .01, weight decay .0001, max 100 epochs, early stopping on validation loss, patience 50, min delta .001, saved model state. Class-balanced oracle initialization and validation labels are additional labeling assumptions. Three seeds (42,43,44), report sample SD. No significance claim. Coverage acquisition finds eligible communities having the lowest absolute labeled count, then picks uniformly among eligible nodes (community coverage) or selects the maximum structural score (structural coverage). Not uniform sampling of communities. Entropy variation is signed H(G)-H(G-v) with natural logs; predictive entropy measures class uncertainty. FeatProp sequential one-medoid adaptation is not the original batch algorithm.

## Mathematical checks and comparison boundaries

E20: 996 nonempty connected Graph Atlas graphs, 3 partitions each = 2988 checks; plus 600 stratified archived graphs. Max error against independent reference below 1e-10. Median Spearman correlation of degree vs structural attribution .942407 among 599 defined correlations on synthetic graphs, not on the citation benchmarks. E21 uses previously inspected data, E28 one seed and same split for both models, no independent generalization or universal superiority claim. E26/E28: 600 graphs, split 384/96/120, 15 epochs, graph regression head; RF comparator uses different inputs. Cite exact experiment IDs and preserve all negative results.

All earlier pilot experiments, rejected alternatives and examined projects remain in the historical register and RESEARCH_APPENDIX_FA.md. The final appendix must include them without counting repeated legacy runs as independent evaluations.
