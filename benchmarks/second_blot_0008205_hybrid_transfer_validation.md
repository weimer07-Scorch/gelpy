# GelPy-AMP v0.2.0 — out-of-sample hybrid validation on 0008205_01_Chemi.TIF

Status: **experimental transfer test**, not absolute densitometry validation. Source SHA256 `5c47cd5baa2a704c752b76798f8b55e241b3b97915e656e964c5499d3d5f3009`; native shape (1082,734), dtype float16, zero native zero pixels. Source pixel values never inverted, smoothed or rescaled for quantification.

Nine new lanes identified at native x=[151,202,251,297,345,392,435,481,529]. The original PHF1 ROI geometry does **not** carry over; 45 new test-only Q01–Q05 band rectangles were detected from the new image, are NOT approved, and are not matched to PHF1 identities. All have width 32px, height 12px. Broad band-exclusion ranges used for anchor training, individual expanded Q-ROIs used for local flank sampling; this is an image-specific adaptation.

The published PHF1 prototype was followed for five 7-row lane anchors, median-of-upper/lower signed residuals, 50% blending, and radius scan 12/18/28/40. New image had 81 geometric pseudo-controls in predetermined y windows, withheld from anchor and local-background fitting, not selected by intensity or local sample eligibility. Controls may include diffuse unknown signal.

| Method | Controls valid | Median absolute residual / pixel | RMS |
|---|---:|---:|---:|
| 5-anchor lane curve only | 81/81 | 0.000133 | 0.000356 |
| Hybrid 12px, 50% | 81/81 | 0.000070 | 0.000161 |
| Hybrid 18px, 50% | 81/81 | 0.000075 | 0.000162 |
| Hybrid 28px, 50% | 81/81 | 0.000090 | 0.000166 |
| Hybrid 40px, 50% | 81/81 | 0.000086 | 0.000168 |
| Hybrid 18px, 100% | 81/81 | 0.000027 | 0.000080 |

For 18px 50% hybrid, both flanks available in 43/45 provisional band ROIs (not Q01 and Q02, lane 5). At radius40, 45/45 supported but longer-distance background risks differ. Weak-band radius18/28/40 relative median variation 50% vs 100% local: Q03 7.1% vs 93.0%, Q04 0.9% vs 2.2%, Q05 6.5% vs 17.6%. Full local correction has better pseudo-control errors, but less stable Q03 with radius.

Conclusion: same 50%-local hybrid improves geometric pseudo-controls on second TIFF, suggesting transferability; still does **not** establish accurate real-band quantification, reliable band identities, or optimal weight. Need approve ROI geometry, cross-blot independent blank/dilution/linearity controls, and prespecify adaptive radius and QC. Reproducible script/CSV/figures are contained in user conversation export `GelPy_AMP_v020_second_blot_validation.zip`; not merged to GelPy engine.