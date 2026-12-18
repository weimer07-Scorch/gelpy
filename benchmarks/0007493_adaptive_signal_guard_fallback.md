# 0007493 — Adaptive signal-guarded background fallback (v0.2.0 experimental)

## Implementation

Implemented executable standalone `implement_7493_guard_fallback.py` on native float16 `0007493_01_Chemi(1).TIF`, using **approved tilted lane x(y) centerlines** and **unchanged 40 provisional C01–C05 ROI regions**. No image transformation applied to quantitative pixels. Exported code, CSV tables, visuals and manifest as `GelPy_AMP_7493_adaptive_fallback_validation.zip` in analysis conversation. This is an experimental standalone analysis, **not merged into validated GelPy package**.

Predeclared algorithm: five signal-safe anchors per lane define piecewise-linear background; profile-derived signal mask excludes band peaks/tails and consensus regions. For each band, select nearest five **eligible original-image rows** from each flank, first within 28px then extending unavailable sides to 40px. A minimum three-pixel gap separates band edges from flank sampling. If both sides available, subtract 50% of the mean baseline-relative flank residual. If exactly one side available, subtract 25% of that flank residual. If neither available, use the lane-curve baseline alone. Maintain signed negative values. The experiment also tested one-sided 50%, strict two-sided, and unguarded flanks.

## Results

Of 40 ROIs, **24 use two-sided** and **16 use one-sided** (10 above, six below); none require lane-only fallback in this dataset, although implemented. For C02, lanes 1–6 use clean **below-only** samples; lanes 7–8 use both sides.

14 researcher-designated technical duplicate band comparisons (C01, C02, C05 in four duplicate pairs; C03 only in pairs 3/4 and 7/8; C04 excluded). No true dilution ratio is known, so dilution-response linearity not evaluable.

| Method | Valid/14 | Median CV (%) |
|---|---:|---:|
| Five-anchor signal-safe baseline | 14 | 13.92 |
| Guarded adaptive fallback, 25% one-sided | 14 | 15.96 |
| Guarded adaptive fallback, 50% one-sided | 14 | 18.35 |
| Guarded strict two-sided only | 5 | 34.19 |
| Unguarded local 50% (matching nearest-five-row strategy) | 14 | 16.67 |

CV baselines all same five signal-safe anchors; medians of unequal populations (strict two-sided n5) **not directly comparable**. Paired median CV change for 25% fallback vs baseline -0.17 percentage points (mixed directions); overall median CV is higher with fallback, so no proven reproducibility advantage.

41 geometrically eligible signal-free *proxy* controls, not experimentally verified blanks:

| Method | Controls | Median absolute residual/pixel | RMS |
|---|---:|---:|---:|
| Five-anchor | 41 | 0.000289 | 0.001176 |
| Guarded 25% fallback | 41 | 0.000161 | 0.000750 |
| Guarded 50% fallback | 41 | 0.000161 | 0.000619 |
| Guarded strict two-sided | 34 | 0.000089 | 0.000493 |
| Unguarded hybrid | 41 | 0.000161 | 0.000559 |

## Decision

One-sided fallback is **feasible and contamination-aware** but has *not* improved duplicate reproducibility. Preserve five-anchor-only as comparison reference, with guarded fallback as experimental QC-constrained alternative. Further validation should use independent known-negative regions or dilutions with known concentrations, and reviewer-approved band ROIs; do not tune fallback weights to improve duplicate CV on this blot. For publication-grade quantification require acquisition linearity QC, independent measurements, and transparent missing/negative handling.

The original 0007493 and PHF1 source pixels and ROI geometry remain unchanged.