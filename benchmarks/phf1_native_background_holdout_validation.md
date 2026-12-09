# PHF1 float16 background holdout validation — GelPy-AMP v0.2.0

**Status:** exploratory background method evaluation, not validated biological quantification.

Source `0008202_01_Chemi.TIF`, native float16 data unchanged. Researcher-approved geometry: 99 ROI masks unchanged. Pinned GelPy `robust_plane` order=1 probabilistic IRLS mathematical core reproduced from source, **not run through installed GelPy CLI**. Compared to two-sided local median backgrounds formed from unsmoothed native pixels after excluding all approved bands with a 3px dilated safety margin. Local flank distances 12, 18, and 28 native pixels. Both sides require at least 12 eligible samples. Signed signal residuals retained.

99 held-out pseudo-negative ROIs had the same dimensions and lane x-location as matching approved band ROIs and were placed in nearest geometrically permissible gaps within 55 native pixels; their locations were not selected by signal brightness. They are *not guaranteed signal-free* because unannotated bands, tails, and diffuse tau can persist.

## Results on 99 pseudo-controls

| Method | Valid control regions | Median absolute corrected mean pixel | RMS corrected mean pixel | Negative corrected regions |
|---|---:|---:|---:|---:|
| Pinned GelPy global plane | 99 | 0.001936 | 0.001940 | 0 |
| Masked local 12px | 99 | 0.000057 | 0.000120 | 33 |
| Masked local 18px | 99 | 0.000074 | 0.000121 | 32 |
| Masked local 28px | 99 | 0.000083 | 0.000135 | 29 |

Median signed corrected mean per pixel in pseudo-controls: global +0.001936, local12 +0.000023, local18 +0.000034, local28 +0.000044. The global plane appears to systematically underfit the local baseline within the gel lanes. These are *proxy comparisons*, not independent known-truth accuracy measurements.

## Availability and sensitivity in approved bands

Local12 available for 75/99 approved ROIs, local18 87/99, local28 96/99 under a strict both-side eligibility rule. Bands N06 and N07 are sensitive to chosen flank extent and have variable upper/lower local backgrounds. Their values remain provisional, particularly the weak bands and lane 9. No arbitrary zero-clipping of signed residuals permitted.

## Recommendation

Use **neighbor-masked local background as experimental primary candidate**, with adaptive flank sampling and explicit per-ROI QC, but do not label it calibrated/validated until (1) all 99 bands have eligible uncontaminated flanks or are flagged nonquantifiable, (2) independent blank/background areas are reviewed visually and on separate blots, (3) sensitivity to flank extent and local gradients is bounded, and (4) matched negative controls or dilution-series linearity/unsaturated acquisitions establish measurement accuracy. Do not silently switch background models for individual lanes without a documented rule. Keep pinned global plane as sensitivity/legacy comparator.

Exported numerical results, overlays, Python reproduction script and manifest reside in the conversation artifact `GelPy_AMP_v020_background_holdout_validation.zip`.
