# PHF1 v0.2.0 — Exploratory background-correction sensitivity

**Status:** experimental, not approved quantitative densitometry.

Source: unchanged 8-bit PHF1 TIFF (SHA256 `06a3fb12a6e4f2bb8a958970afa06ab8726cc82cb298f91c21621c89e6ad147f`), original crop `400,600,1380,1450`. ROI set: 99 researcher-approved fixed-geometry regions, 11 consensus bands × 9 lanes. ROI coordinates and dimensions remain fixed.

Two independently implemented comparison algorithms were evaluated on the same inverted native pixel values: (1) median of adjacent rows 3–12 px from each ROI, and (2) an asymmetric iteratively reweighted quadratic low-envelope background surface. The second is a **proxy**, **not the actual GelPy `robust_plane` implementation**. Both preserve signed net intensity and make no smoothing/warping changes to the source image.

**Major QC findings:** band N08 contains 2,019 zero-valued native pixels in its approved ROIs, all in lanes 1–7, indicating potential detector clipping/saturation that must be examined in original acquisition metadata. Methods differ substantially for weaker bands (cross-lane Spearman correlations by band: N01 0.667, N02 0.117, N03 0.233, N04 0.433, N06 0.217, N07 -0.017, N08 0.950, N09 -0.033, N10 0.250, N14 0.267, N15 0.117). The naive local flanks can overlap neighboring bands and the quadratic surface model may inadequately represent the background; neither method is approved. These differences should not be treated as actual GelPy-to-local agreement.

The comparison package and executable stand-alone script were exported within the ongoing ChatGPT PHF1 analysis. Do not substitute these provisional measurements for validated total-tau-normalized results. Next: run the actual pinned GelPy background model against the same ROI geometry, validate detector linearity and clipping, and evaluate local backgrounds that exclude neighboring bands.
