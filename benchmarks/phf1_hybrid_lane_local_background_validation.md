# PHF1 native float16 hybrid-background validation — experimental

## Input and reproducibility
Native source: `0008202_01_Chemi.TIF` (`float16`), all 99 researcher-approved ROI rectangles preserved. Original source intensity unchanged. Experimental Python driver `validate_hybrid_phf1.py` and all CSVs and plots exported as `GelPy_AMP_v020_hybrid_validation.zip` in the analysis conversation, **not integrated into GelPy production code**.

## Method
Place 10 predeclared target control Y positions per lane, choose closest geometrically safe gap within ±28 native pixels (without looking at image intensity or prefiltering based on local-background eligibility). This yields **65 independent-by-selection geometrical pseudo-controls**, 7–8 per lane. These are *not proven signal-free*: they are from the same image, so not fully statistically/biologically independent. Exclude all controls and approved ROI masks (plus buffers) while choosing 5 unsmoothed 7-row anchor windows per lane. Create a piecewise-linear lane baseline. For each ROI, calculate median residual (raw - lane baseline) separately in upper/lower flank regions, with all approved regions and controls masked. Hybrid = baseline + weight × mean(top residual median, bottom residual median). Weight tested 0,.25,.5,.75,1; flank radius tested 12,18,28,40 native pixels. Keep signed net intensities.

## 65 control regions — headline results

| Method | Median absolute corrected intensity/pixel | RMS |
|---|---:|---:|
| 5-anchor curve alone | 0.000075 | 0.000122 |
| Hybrid 12 px, weight .50 | 0.000044 | **0.000093** |
| Hybrid 12 px, weight 1.00 | **0.000029** | 0.000107 |
| Hybrid 18 px, weight .50 | 0.000045 | 0.000097 |
| Hybrid 18 px, weight 1.00 | 0.000032 | 0.000114 |
| Hybrid 28 px, weight .50 | 0.000056 | 0.000101 |
| Hybrid 40 px, weight .50 | 0.000057 | 0.000106 |

## Coverage on approved *protein band* ROIs under strict flank exclusion

18 px = **57/99** bands; 28 px = **81/99**; 40 px = **99/99**. Crucially, these counts reflect exclusion of the entire independent control mask in addition to the bands; they should not be treated as normal production coverage. No silent fallback was used. Wider background windows improve coverage at the cost of potentially sampling farther, biologically different background.

## Weak-band radius sensitivity

Median relative range over 18,28,40 px for hybrid weight .5: N04 ~6%, N06 ~14%, N07 ~2.5%, N14 ~8%. At weight 1: N04 ~23%, N06 ~45%, N07 ~5.7%, N14 ~15%. N06 is the key remaining weakness. Zero correction weight gives zero window sensitivity by definition, not evidence of accuracy.

## Decision

A **50% local correction** is a promising experimental compromise when local samples are available and the baseline is reasonable. It improves control RMS versus zero or full local correction for several radii, and limits N06 radius sensitivity, but cannot be designated the production default yet. The 12px median-control advantage does not overcome severe coverage restrictions beside crowded bands; test a predeclared adaptive-radius, fixed-weight strategy with genuinely independent controls on another gel if possible. Geometric controls may still contain diffuse/unrecognized protein. Background accuracy, detector linearity, and actual true band signal recovery remain unvalidated. Do not change any ROI center/dimensions or choose a method based on maximizing bands.

Artifacts exported to user include `hybrid_all_ROI_and_controls.csv`, `holdout_and_band_metrics.csv`, `weak_band_window_sensitivity.csv`, `independent_geometric_controls.csv`, `hybrid_anchor_windows.csv`, `hybrid_tradeoff.png`, `independent_controls_and_anchors.png`, `manifest.json`, and source script.
