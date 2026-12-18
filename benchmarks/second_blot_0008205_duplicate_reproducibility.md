# 0008205 duplicate-lane validation — GelPy-AMP v0.2.0

Experimental comparison with **confirmed technical duplicate pairs 1/2, 3/4, 5/6, 7/8**; separate pairs may have different concentrations, exact dilution ratio unknown. Lane 9 excluded. Five provisional band IDs Q01–Q05; **not approved** by researcher.

## Correction of prior artifact
Previous validation export reported 43/45 valid hybrid band ROIs but its actual saved measurement CSV had *zero hybrid band values*. The root cause was erroneously including the holdout background-control mask when sampling band flanks. Recalculated 45 band ROIs on the original native float16 image using the same source and same coordinates, excluding only expanded band ROIs during local sampling. Controls remain withheld from five-anchor fitting. This corrects the inconsistent export; do not treat it as a demonstration that the earlier numerical results were valid.

Two-lane sample coefficient of variation: 100 × sample SD / mean; finite positive intensity required for both duplicates. No imputation; missing counts reported.

| Method | Valid duplicate comparisons (out of 20) | Median CV |
|---|---:|---:|
| Five-anchor curve only | 20 | 9.12% |
| 18px, 50% hybrid | 18 | 9.59% |
| 18px, full local | 16 | 12.43% |
| 28px, 50% hybrid | 18 | 11.60% |
| 40px, 50% hybrid | 20 | 8.27% |

Missing pairs mean median CV comparisons are not always paired/matched. Approximate median CV for Q01–Q05 under 18px 50%: 3.0%, 7.5%, 9.6%, 22.8%, 24.6%. Under five-anchor only: 2.6%, 7.0%, 11.2%, 19.3%, 23.7%. Weaker bands remain variable.

## Interpretation
The tested 18px 50% hybrid does **not** clearly outperform five-anchor alone in same-concentration duplicate repeatability, even though background-control residuals improved. 40px hybrid appears slightly better by overall median CV but may sample unrelated background farther away and was considered post hoc, so should **not** be adopted based on this comparison. Duplicate consistency is not an accuracy ground truth; technical pairs are not independent biological replicates. Need researcher approval of Q ROIs and preferably a separate dilution calibration/negative controls to establish quantitative accuracy. Do not optimize parameters solely on this single blot.

Reproducible artifacts: `GelPy_AMP_duplicate_reproducibility_validation.zip` in the analysis conversation: recalculated band measurements, 100 per-band/pair/method comparisons, summaries, charts, source script and manifest.