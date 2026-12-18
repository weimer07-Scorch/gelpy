# PHF1 cross-blot reapplication of 0007493 signal-aware background algorithm

**Status:** independent-source method transfer and sensitivity test only; **NOT validated quantitative improvement**.

Input: researcher-approved 99 PHF1 ROIs, unchanged, on original float16 `0008202_01_Chemi.TIF`; the earlier 8-bit RGBA exported image was not used for signal integration. The signal-mask + adaptive local fallback parameter rules were copied from 0007493: low-envelope 20th percentile/81 rows, 8-row Gaussian smoothing *for mask only*, peak threshold max(3×robust MAD noise, 0.00038 native), 3-row dilation, approved ROI ±5 rows; five nearest safe rows each side within 28 then 40 px; 50% correction when both sides, 25% correction when one, lane-only when none; signed net values, no intensity smoothing/warping.

Anchor targets were **geometrically adapted** to PHF1's image analysis window (185–740 native y) rather than transplanting 0007493 literal y coordinates. New safe-anchor fitting reached only 4 rather than 5 anchors per lane when validation controls were explicitly withheld. Therefore this is effectively a **four-anchor safe-baseline variant** and not a like-for-like five-anchor method comparison.

Two holdout protocols:
1. Prior 87 geometrically selected PHF1 controls withheld (primary historical-comparison set): 37/99 band ROIs two-sided, 37/99 one-sided, 25/99 lane-baseline-only.
2. More stringent withholding of those 87 plus 90 additional geometrical controls (177 reservation regions): 30/99 two-sided, 21/99 one-sided, 48/99 lane-only. Note 90 patches are additional independently predefined geometrical locations and may include real diffuse signals.

**Historical 87-control results, all regions (native intensity mean/pixel):**

| Model | Median absolute residual | RMS |
|---|---:|---:|
| Previously published PHF1 five-anchor baseline | 0.000137 | 0.000233 |
| Retest safe-anchors only (4 per lane) | 0.000244 | 0.000359 |
| Retest guarded adaptive fallback | 0.000197 | 0.000336 |

The guarded correction improves the new *four-anchor* baseline, but **does not improve upon the original five-anchor** on the same 87 controls. Under stricter 177-patch withholding, historical-control medians are: old five-anchor 0.000137, new safe-anchors 0.000280, guarded adaptive 0.000227. New geometrical controls are withheld from model fitting in the strict test, but are not guaranteed true negatives.

Same-ROI signed integrated values are all computable for new method (including baseline-only fallback), but value availability is **not proof of accuracy**. Across 99 ROI net values, Spearman rank correlation between old five-anchor and new guarded fallback ~0.89; for strong N08 ~0.98 but weak N14 ~0.22 (87-control design), demonstrating a lack of cross-method stability for some faint bands. Positive-only comparisons would bias conclusions: keep signed negative values.

**Important cautions**: No external known-negative ground truth; the old 87 controls were constructed using an earlier geometric/local-eligibility selection and are not independently confirmed protein-free. This is one image with three biological lanes per condition, not technical replicate CV. Historical old and newly re-fitted method differed in anchor eligibility, so score differences cannot be attributed uniquely to the signal mask. Method transfer revealed sensitivity to background-anchor coverage: four reliable anchors rather than five with withheld controls and many ROIs lacking safe local flanks.

**Decision**: Keep original PHF1 five-anchor as quantitative reference; the signal mask is defensible as a protective QC filter, but the guarded hybrid/fallback has **not** shown improved quantitative accuracy or residuals on original PHF1. Do not elevate it to default based on apparent coverage or correlation with prior measurements. Next develop pre-specified minimum anchor coverage/spacing QA, stronger anchor selection independent of background-control selection, and sensitivity checks on strong and weak band recovery. Do not tune thresholds to maximize agreement on this dataset.

Downloadable reproducible artifacts in conversation: `GelPy_AMP_PHF1_signal_guard_retest.zip` (strict withholding both control sets, 99 matched ROI table, 87 + 90 background controls, masks, overlay, script, manifest); `GelPy_AMP_PHF1_87control_retest.zip` (historical-only 87 controls withheld). No GelPy production code modification.