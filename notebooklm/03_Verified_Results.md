# Verified numerical results — E36

Use full CSVs for exact values; rounded values here are for slides. All metrics measured locally, no external benchmark figures.

## RF ablation: MAE, 10,000 graphs
| split   | target          | features   |   train |   test |    mae |     r2 |
|:--------|:----------------|:-----------|--------:|-------:|-------:|-------:|
| grouped | diameter        | base       |    8000 |   2000 | 1.0734 | 0.9317 |
| grouped | diameter        | h1         |    8000 |   2000 | 1.0813 | 0.9303 |
| grouped | diameter        | h2         |    8000 |   2000 | 1.0643 | 0.9318 |
| grouped | diameter        | raw        |    8000 |   2000 | 1.0684 | 0.9324 |
| grouped | diameter        | normalized |    8000 |   2000 | 0.9940 | 0.9425 |
| grouped | spectral_radius | base       |    8000 |   2000 | 0.1772 | 0.9956 |
| grouped | spectral_radius | h1         |    8000 |   2000 | 0.1748 | 0.9957 |
| grouped | spectral_radius | h2         |    8000 |   2000 | 0.1770 | 0.9956 |
| grouped | spectral_radius | raw        |    8000 |   2000 | 0.1755 | 0.9956 |
| grouped | spectral_radius | normalized |    8000 |   2000 | 0.1648 | 0.9961 |
| size    | diameter        | base       |    7329 |   2671 | 1.3142 | 0.9326 |
| size    | diameter        | h1         |    7329 |   2671 | 1.3008 | 0.9329 |
| size    | diameter        | h2         |    7329 |   2671 | 1.3356 | 0.9288 |
| size    | diameter        | raw        |    7329 |   2671 | 1.3085 | 0.9310 |
| size    | diameter        | normalized |    7329 |   2671 | 1.1926 | 0.9358 |
| size    | spectral_radius | base       |    7329 |   2671 | 1.1392 | 0.9324 |
| size    | spectral_radius | h1         |    7329 |   2671 | 1.1089 | 0.9339 |
| size    | spectral_radius | h2         |    7329 |   2671 | 1.1422 | 0.9320 |
| size    | spectral_radius | raw        |    7329 |   2671 | 1.1181 | 0.9331 |
| size    | spectral_radius | normalized |    7329 |   2671 | 1.0730 | 0.9327 |

## Matched GCN: 120 test graphs
| target          |   count |   plain_mae |   entropy_mae |   rf_mae |   relative_mae_reduction_pct |   plain_r2 |   entropy_r2 |   rf_r2 |
|:----------------|--------:|------------:|--------------:|---------:|-----------------------------:|-----------:|-------------:|--------:|
| diameter        |     120 |      4.7770 |        4.0232 |   1.3543 |                      15.7800 |     0.1383 |       0.3317 |  0.9129 |
| spectral_radius |     120 |      1.6432 |        1.6729 |   0.4012 |                      -1.8074 |     0.8149 |       0.8250 |  0.9842 |

## Active learning: Macro-F1 (%) mean and sample SD (percentage points), 3 seeds
| dataset   | strategy                |   seeds |   aulc_mean_pct |   aulc_sample_sd_pp |   final_mean_pct |   final_sample_sd_pp |
|:----------|:------------------------|--------:|----------------:|--------------------:|-----------------:|---------------------:|
| Cora-ML   | age                     |       3 |         58.4543 |              7.4975 |          67.2637 |               8.3957 |
| Cora-ML   | community_coverage      |       3 |         57.7328 |              4.9979 |          68.4956 |               5.8896 |
| Cora-ML   | graph_entropy_variation |       3 |         55.9721 |              2.3084 |          58.4943 |               9.5835 |
| Cora-ML   | predictive_entropy      |       3 |         54.3018 |              6.1737 |          65.3341 |               1.1290 |
| Cora-ML   | random                  |       3 |         60.6052 |              4.7993 |          72.1791 |               1.6451 |
| Cora-ML   | structural_coverage     |       3 |         58.7799 |              2.7337 |          65.1573 |               4.5746 |
| Cora-ML   | structural_entropy      |       3 |         52.4335 |             11.3477 |          62.5045 |               7.4440 |
| CiteSeer  | community_coverage      |       3 |         62.8921 |              4.0322 |          67.0323 |               6.1276 |
| CiteSeer  | degree                  |       3 |         59.8724 |              5.7056 |          61.8362 |               2.6051 |
| CiteSeer  | feat_prop               |       3 |         55.7585 |              8.5704 |          58.4496 |               6.9713 |
| CiteSeer  | random                  |       3 |         62.9361 |              1.9298 |          68.2156 |               4.5394 |
| CiteSeer  | structural_coverage     |       3 |         63.2949 |              4.2312 |          65.5119 |               3.2336 |
| CiteSeer  | structural_entropy      |       3 |         59.8559 |              6.7170 |          61.6004 |               3.4649 |

## Paired AULC difference (combined minus baseline, percentage points)
| dataset   | baseline           |      42 |      43 |      44 |    mean |   sample_SD |
|:----------|:-------------------|--------:|--------:|--------:|--------:|------------:|
| Cora-ML   | random             |  2.6676 | -5.7349 | -2.4085 | -1.8253 |      4.2315 |
| Cora-ML   | structural_entropy | 18.0283 |  0.9427 |  0.0682 |  6.3464 |     10.1262 |
| Cora-ML   | community_coverage |  5.7004 | -5.1199 |  2.5608 |  1.0471 |      5.5667 |
| CiteSeer  | random             |  1.1470 |  2.2033 | -2.2739 |  0.3588 |      2.3404 |
| CiteSeer  | structural_entropy |  0.4606 |  3.6334 |  6.2229 |  3.4390 |      2.8861 |
| CiteSeer  | community_coverage |  6.9895 |  1.5980 | -7.3792 |  0.4028 |      7.2585 |

## Classical timing (seconds, 2000 graphs; excludes feature extraction)
| target          | method       |    mae |   seconds |   training_seconds |    n |
|:----------------|:-------------|-------:|----------:|-------------------:|-----:|
| diameter        | two_sweep    | 0.1475 |    0.1269 |             0.0000 | 2000 |
| diameter        | exact_bounds | 0.0000 |    1.3611 |             0.0000 | 2000 |
| spectral_radius | eigsh        | 0.0000 |    1.5925 |             0.0000 | 2000 |
| diameter        | RF_base      | 1.0734 |    0.0180 |             0.9574 | 2000 |
| diameter        | RF_entropy   | 1.0684 |    0.0181 |             1.4260 | 2000 |
| spectral_radius | RF_base      | 0.1770 |    0.0215 |             0.9542 | 2000 |
| spectral_radius | RF_entropy   | 0.1755 |    0.0208 |             1.4119 | 2000 |

## Label placement (mean of 30 graphs)
|   swap_fraction |   label_entropy |   edge_homophily |   adjusted_homophily |   label_informativeness |
|----------------:|----------------:|-----------------:|---------------------:|------------------------:|
|          0.0000 |          1.0000 |           0.8756 |               0.7508 |                  0.4592 |
|          0.2500 |          1.0000 |           0.7180 |               0.4356 |                  0.1433 |
|          0.5000 |          1.0000 |           0.5911 |               0.1815 |                  0.0250 |
|          0.7500 |          1.0000 |           0.5081 |               0.0153 |                  0.0014 |
|          1.0000 |          1.0000 |           0.4892 |              -0.0225 |                  0.0016 |

All 21 curve points are in 08_Data/learning_curves.csv (mean and SD are fractions, multiply by 100 for percentages). Cora per-seed source fractions; CiteSeer per-seed source already percentages.
