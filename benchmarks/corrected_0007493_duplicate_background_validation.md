# Corrected blot reassignment and independent 0007493 validation

**Source:** uploaded `0007493_01_Chemi(1).TIF`; native float16 (943 rows × 992 columns), SHA256 `a9435d832f1af5849ec3bcc0d2b252bb1499eb2ba1da0e7c722835fd3bcdecbb`; no exact-zero pixels.

**Correction to previous work:** The user explicitly confirmed that four same-concentration duplicate pairs (lanes 1/2, 3/4, 5/6, 7/8) apply to **0007493**, not **0008205**. Do not use the previous 0008205 duplicate analyses as experimental validation. Eight sequential sample lanes on left of central internal marker were assigned x centers [205,253,301,350,399,447,496,535]; center marker near x=566 and right-hand lanes excluded. Lane8 borders the marker and is high risk for marker spillover at lower y.

Unsmoothed native lane profiles yielded five provisional candidate bands: C01 y308 (12px height; detected 8/8), C02 y349 (12px; 8/8), C03 y426 (14px; 5/8), C04 y506 (18px; 8/8, diffuse), C05 y586 (14px; 7/8). Each has same 20px horizontal ROI across all lanes; lane-specific center proposals are allowed. All geometry provisional **not approved**. The weak C03 positions are sometimes consensus-only, not positive detection.

Compared a five-anchor piecewise linear per-lane background baseline with masked local two-sided correction at radii 18,28,40 and blend weights 0,0.5,1. Five anchor positions near native y=[259,396,485,655,765] (geometric selection independent of heldout control brightness). 48 fixed-position geometric pseudo-negatives excluded from anchor training; these are *not experimentally confirmed signal-free*. Original image pixels not inverted or stretched for integration. Sample SD/mean CV computed for strictly positive duplicate net values, with missing results excluded and reported.

| Model | Valid duplicate band-pairs /20 | Median duplicate CV | Median absolute pseudo-control residual/pixel |
|---|---:|---:|---:|
| Five anchors alone |16|14.83%|0.000509|
| Hybrid 18px 50% |16|15.78%|0.000330|
| Hybrid 28px 50% |15|14.92%|0.000314|
| Hybrid 40px 50% |15|14.90%|0.000273|
| Full local 18px |17|17.49%|0.000218|
| Full local 40px |14|13.18%|0.000290|

On the 15 comparisons common to the anchor-only and hybrid28 methods, median CV ~14.36% versus ~14.92%; median within-pair difference -0.11 percentage points. This is no clear reproducibility win. Weak C02–C05 vary substantially; lane8 marker-adjacent bands particularly require review.

**Decision:** Maintain five-anchor baseline as comparison reference, hybrid as experimental candidate only. Obtain manual approval of the correct 0007493 band map and inspect marker spillover before finalizing background and quantification. No dilution linearity claim (different pair concentrations not calibrated). Artifacts in conversation: `GelPy_AMP_7493_corrected_validation.zip` (reproducible driver `run_7493_validation.py`, 40 ROI map, measurements, 48 controls, paired CV table, summary, overlays and manifest).