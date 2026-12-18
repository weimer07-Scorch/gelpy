# GelPy-AMP v0.2.0 — Historical anchor position vs eligibility diagnostic

**Status:** Diagnostic reanalysis, not approval of a new background default. Sources: native float16 `0008202_01_Chemi.TIF` and `0007493_01_Chemi(1).TIF`. Approved PHF1 ROIs unchanged (99); approved tilted 0007493 lane paths and provisional C01–C05 ROIs unchanged (40). The user requested isolation of the historical five-anchor method's unexpectedly better duplicate performance.

## Source and numerical replay verification

The original historical five-anchor *positions* and the recent signal-excluded fixed-five and adaptive positions were remeasured against the exact same original image pixels with the exact same per-ROI integrator. Historical band intensities reproduced stored values to floating-point roundoff (median absolute error ~1e-16; Spearman 1.0 on both blots). Thus the comparison discrepancy derives from **background anchor placement/sampling eligibility**, not unintended differences in source TIFF, image inversion, lane location, or integrated ROI geometry.

## Anchors flagged by the newer signal mask

- PHF1: **9/45** historical anchor windows intersect current excluded-signal pixels.
- 0007493: **13/40** historical anchor windows intersect current excluded-signal pixels.
- All recently selected fixed-five/adaptive windows lie outside the new signal mask by construction.

A mask intersection is a warning, **not** proof of actual protein contamination; false positives are plausible. Historical placement and mask eligibility are confounded in this diagnostic.

## Same 87 PHF1 and 56 0007493 geometric control regions

Median absolute residual / original signal pixel:

| Blot | Historical anchor coordinates (replayed) | New fixed-five | Adaptive |
|---|---:|---:|---:|
| PHF1 (87) | 0.000137 | 0.000154 | 0.000161 |
| 0007493 (56) | 0.000563 | 0.000417 | 0.000410 |

But of these controls **21/87 PHF1 and 15/56 0007493 intersect the current signal mask** and should not be treated as guaranteed true negatives. Restricting to unflagged control regions:

| Blot | N unflagged | Historical | New fixed-five | Adaptive |
|---|---:|---:|---:|---:|
| PHF1 | 66 | 0.00010742 | 0.00012142 | 0.00012142 |
| 0007493 | 41 | 0.00040237 | 0.00032150 | 0.00032150 |

Even those unflagged regions are geometric, not experimentally confirmed blanks.

## 0007493 duplicate CV

14 researcher-selected band-pair comparisons (C01,C02,C05 x four pairs, C03 only pairs 3/4 and 7/8). Historic anchor method has positive values for 13/14; new fixed and adaptive for 14/14. On the **13 matched positive** comparisons, median CV: historical **11.83%**, new fixed-five **17.59%**, adaptive **17.59%**. Within matched comparisons, median CV increase relative to historical: fixed-five +3.23 percentage points; adaptive +0.80 pp. Comparisons are heterogeneous and all come from one blot.

## Decision

The incremental 3–7 adaptive anchor count is **not demonstrably better** than new fixed-five when both use the same signal mask and control reservations. The historical placement can yield better duplicate agreement, but a substantial fraction of its anchors violate the new safety mask. That suggests a potential safety-versus-reproducibility tradeoff, not an established accuracy gain for either.

Next engineering priority: visually audit the **flagged original anchor windows**, determine which represent actual tails versus overzealous masking, then prespecify eligibility and QC. Do not tune thresholds to optimize duplicate CV on these same blots.

Reproducible file from conversation: `GelPy_AMP_anchor_ablation.zip`, containing `anchor_ablation.py`, independent remeasurement tables, masked-vs-unmasked controls, matched duplicate CV, charts and provenance. New script is an offline diagnostic and has not been integrated into GelPy's released engine.
