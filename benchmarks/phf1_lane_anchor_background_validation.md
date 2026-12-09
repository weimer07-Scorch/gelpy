# PHF1 native Chemi — lane-anchor background validation

**Status: experimental.** Source native float16 `0008202_01_Chemi.TIF`, SHA256 `3bcd3ad4ef86979afd12e7965787406ede14d73b62270a6691bf49e17c6d2e37`. All 99 user-approved ROIs held fixed; source pixels unchanged.

Compared: (1) constant median of five background anchor intensities per lane, (2) piecewise-linear three-anchor curve, (3) piecewise-linear five-anchor curve, (4) masked local flank 18/28px methods, and (5) pinned GelPy robust_plane mathematical source reproduction (not installed CLI). Each 7-row anchor window selected from lane pixels outside expanded approved-band masks and *outside all heldout controls with five-row margins*, with vertically distributed targets and low local MAD/row variations; no heldout brightness was used to choose training windows.

Of 99 pseudo-control labels in previous benchmark, **87 represent distinct physical rectangles**. These are not independently verified blanks and the original control construction required eligible local18 flanks; this selection may favor local approaches.

## 87 distinct pseudo-control results

| Method | Valid | Median absolute corrected intensity / pixel | RMS residual |
|---|---:|---:|---:|
| Single lane median (5 anchors) | 87 | 0.000380 | 0.000438 |
| 3-anchor lane curve | 87 | 0.000232 | 0.000326 |
| 5-anchor lane curve | 87 | 0.000137 | 0.000233 |
| Masked local18 | 87 | 0.000069 | 0.000122 |
| Masked local28 | 87 | 0.000079 | 0.000138 |
| GelPy global robust_plane | 87 | 0.001875 | 0.001897 |

All 99 real ROI results computable for anchor methods; local18 had eligible top and bottom samples for 87/99 real ROIs, local28 for 96/99. Five-anchor model is superior to the single-value and three-anchor approaches in this test, **but not to masked local**. N06 and N07 corrected net intensities from the five-anchor model exceed local18 by substantial amounts (median relative deviation vs curve5 approximately 58% for both). Three-to-five-anchor variation approximately N06 10%, N07 3%, N04 55%, N14 49%; percent instability worsened by low-signal denominator.

Some anchors may contain unannotated diffuse signal/band tails. Conclusions remain **relative method sensitivity only**; no absolute densitometry accuracy, independent exposure linearity, or inter-blot reproducibility validated. Recommend local method as current leading candidate and lane-curve as a secondary fallback/prior, to be tested with independent blanks and additional blots.

Artifacts in current conversation: `GelPy_AMP_v020_lane_anchor_validation.zip` (reproduction script, figures, CSVs, manifest).