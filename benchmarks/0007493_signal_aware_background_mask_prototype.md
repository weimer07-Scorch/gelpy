# GelPy-AMP 0.2.0 — signal-aware background exclusion (0007493 experimental prototype)

## Summary
Implemented and executed the **signal mask** against native float16 `0007493_01_Chemi(1).TIF` using researcher-approved curved x(y) lane traces and unchanged 40 *provisional* C01–C05 ROIs. Reproducible executable source: `validate_signal_guard_7493.py` in the conversation artifact `GelPy_AMP_7493_signal_guard_validation.zip`. **Not yet integrated into the GelPy Python package or release.**

For each lane, classify signal intervals by subtracting a 20th-percentile 81-row low-envelope estimate (smoothed only for mask classification, never for intensity integration), flag positive excursions greater than max(3×robust MAD noise, 0.00038 native units), dilate detections by 3 rows, and union with known/consensus band intervals ±5 rows. For local medians sample **only the exact surviving original row indices**; do not re-include excluded rows between two surviving rows. Five nominal geometrically distributed anchor targets are reselected in mask-eligible windows; only 4 non-overlapping safe anchors could be found in two of the eight lanes. All quantitative signal remains original unmodified native data, 20px x(y)-tracked extraction.

Comparison is an **ablation** with the *same newly signal-guarded anchor baseline*: local flank correction either samples unguarded raw rows or uses the guard. The unguarded local-flank ablation is NOT numerically identical to the historical model, since this experiment changes its anchors. 50% local correction and 28,40,60px radius tested; ≥5 clean raw rows each side required for the guarded two-sided correction; otherwise missing not imputed.

## C02 diagnostic
At radius 28 or 40, C02 upper flanks have only [2,4,2,4,3,4,5,6] eligible native rows in lanes 1..8: only lanes 7–8 pass the two-sided five-row threshold. The other lanes are **flagged not locally quantifiable** rather than having contaminating strong-C01-tail pixels substituted. At 60px radius all 8 C02 locations pass the row-count criterion but clean samples are more distant and should carry a spatial-distance warning.

## Targeted duplicate CV (14 comparisons)
| method | valid /14 | median CV |
|---|---:|---:|
| New signal-safe anchor baseline alone |14|13.92%|
| Unguarded-flank, hybrid50 28px ablation |12|14.12%|
| Signal-guarded, hybrid50 28px |5|40.51%|
| Signal-guarded, hybrid50 40px |5|42.00%|
| Signal-guarded, hybrid50 60px |14|16.08%|

The n=5 medians are **selection-biased** and must not be compared as representative of all 14; matched-control comparisons do not show consistent accuracy improvements. For signal-guarded hybrid at 60px, matched anchor CV 13.92% versus guarded 16.08% across 14 comparisons, median within-pair CV difference -0.12 percentage points (mixed directions).

## Pseudo-controls
41 geometric pseudo-control windows passed signal-mask eligibility. Five-anchor median abs residual ~0.000289; unguarded-flank hybrid50 28px ~0.000242 (41 valid); guarded hybrid50 28px ~0.000137 (29 valid); guarded hybrid50 40px ~0.000172 (34 valid); guarded hybrid50 60px ~0.000189 (35 valid). Again eligibility differs and geometric controls are not experimentally validated blank samples.

## Interpretation
**The signal-aware masking mechanism works as a safety layer** and accurately flags likely contaminated C02 upper background regions. It does **not demonstrate** superior overall duplicate CV; strict two-sided sampling can cause high missingness for crowded bands. Need pre-registered one-sided adjustment / baseline-only fallback with QC, sensitivity testing across threshold/anchor selection and a held-out blot/negative controls. Do not select radius or method by maximized duplicate agreement or suppress negative net signals. Researcher approval remains only for lane centerlines, not all C band ROIs.

Generated outputs: exact sampled rows, C02 before/after overlay, lane profiles/exclusion intervals, per-band corrected values and CV, control metrics, manifest, standalone script.