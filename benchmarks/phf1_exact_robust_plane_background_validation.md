# GelPy-AMP v0.2.0 — PHF1 exact-source background-model validation

Status: experimental; **no quantitative release approved**.

The 99 approved ROIs are held fixed. Source TIFF SHA256 `06a3fb12a6e4f2bb8a958970afa06ab8726cc82cb298f91c21621c89e6ad147f`; crop original XYXY `[400,600,1380,1450]`.

## Methods

- Reproduced the *numerical core* of pinned upstream `src/gelpy/core/background/robust_plane.py` (commit `dc7f9b06113255ed353baa23fe08950b1ff287bd`) with its actual documented defaults: linear plane order=1, probabilistic IRLS, signal_prior=0.3, max_iter=15, tol=0.001, subsample=1, no contiguity smoothing, no negative clipping. This is a faithful source-level reproduction, **not an execution of the installed GelPy CLI**.
- Signal orientation: uint8 RGBA source (identical RGB channels; alpha 255), native grayscale /255, inverted as dark-on-light using `1-gray`.
- Comparison: median background in up to 40 pixel neighborhoods above and below the ROI, masking all 99 other approved regions plus 4 pixel vertical and 3 pixel horizontal margins. This is not a validated local background standard.

## Findings

The default robust plane converged in five iterations: coefficients [0.3517851962, -0.0462847864, 0.0310069670], estimated noise sigma 0.0343531292, inlier fraction 0.660202782.

N08: 2,019 source-zero pixels, across lanes 1–7. Fractions by lane 1..9: [2.97%,20.93%,38.89%,20.32%,28.84%,35.39%,6.32%,0%,0%]. This suggests clipping of the dark band within the supplied 8-bit TIFF, but acquisition saturation versus export clipping cannot be distinguished.

Spearman lane-ranking correlations between background methods: N01 0.717, N02 0.583, N03 0.783, N04 0.067, N06 0.400, N07 0.467, N08 0.800, N09 0.400, N10 0.500, N14 0.717, N15 0.683. Negative net measurements: GelPy model 8/99; masked local 1/99. All 99 local neighborhoods had nonempty background samples on both sides after masking.

## Decision

Do not adopt either method as production until clipped-band QC, model sensitivity, raw-versus-acquisition image provenance, and region-specific background reliability are verified. Keep N08 lane 1–7 flagged. No pTau/total-tau ratios should be finalized from these measurements.

Analysis artifacts are available in conversation export `GelPy_AMP_v020_actual_background_validation.zip`: source-level numerical reproduction script, output CSV, summary, N08 QC, plots, and manifest.
