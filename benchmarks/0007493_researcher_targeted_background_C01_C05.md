# 0007493 targeted background model validation (researcher-selected bands)

The researcher approved the **tilted eight-lane centerlines** for 0007493 and identified C01/C02 as clear bands, C03 as useful particularly in duplicate pairs 3/4 and 7/8, C04 as diffuse/exploratory, and C05 as useful weak band. These are target-selection decisions **not approval of every band ROI center/boundary**.

Recomputed from native float16 `0007493_01_Chemi(1).TIF`, using original pixel values, lane-specific x(y) paths and previously proposed equal-width band ROIs. Headline set: 14 possible duplicate band-pair comparisons (C01,C02,C05 in all four pairs, C03 only in pairs 3/4 and 7/8). C04 quantified separately as exploratory, excluded from headline results. Same pixels/ROIs across background methods.

| Method | Positive valid comparisons / 14 | Median CV% |
|---|---:|---:|
| Five anchor lane baseline | 13 | 11.83 |
| Five anchor + 50% local, radius18 | 9 | 14.12 |
| Five anchor + 50% local, radius28 | 12 | 14.88 |
| Five anchor + 50% local, radius40 | 11 | 11.25 |
| Five anchor + 100% local, radius18 | 8 | 22.35 |
| Five anchor + 100% local, radius40 | 11 | 17.64 |

On the **matched, eligible** pair-band subset for each method: radius18 hybrid n9, anchor median 8.02 vs hybrid 14.12; radius28 hybrid n12, anchor 9.92 vs hybrid 14.88; radius40 hybrid n11, anchor 8.02 vs hybrid 11.25. Median within-pair differences all favor anchor-only. C01 has low CV except pair1; C02 is clearly visible but high CV for several pairs; C03 pair 3/4 has a consensus-only (not confidently detected) band in lane4, so intensity accuracy unclear; C05 weak, with high CV in pair7/8.

Geometric non-validated pseudo-control median abs residuals: anchor ~0.000786, hybrid18 ~0.000458, hybrid28 ~0.000461, hybrid40 ~0.000524, full-local18 ~0.000255 in native signal units. These are not measured true-blank accuracy. Band ROI geometry remains provisional, and anchor positions / algorithm here are an independent reproducible **experimental** script rather than a validated GelPy engine integration.

Conclusion: local corrections improve selected proxy background residuals but **do not improve duplicate CV** on this corrected, tracked-lane blot. Do not promote hybrid to default; prioritize C01/C02 band edge and C03 weak detection audits, then validate against independent backgrounds or dilution-series ground truth.

Complete conversation artifact `GelPy_AMP_7493_targeted_background_validation.zip` includes script, native measurements, per-pair CVs, matched comparisons, geometric pseudo-controls, and method figures.