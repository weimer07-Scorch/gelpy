# GelPy-AMP v0.2.0 — adaptive 3–7 anchor full implementation & matched two-blot test

## Status and code

Created **opt-in experimental** implementation in `src/gelpy/amp_adaptive_background.py` and accompanying tests `tests/amp/test_adaptive_background.py` on branch `develop/GelPy-AMP-v0.2.0`. Existing lane detection, upstream `robust_plane`, and default quantification paths remain unchanged. Local offline smoke tests for candidate masking, selection, native pixel immutability, missing-window handling, and signed measurement succeeded. GitHub CI/package installation was not executed; code is experimental and not the production default.

Complete reproducible two-image driver `run_crossblot.py`, standalone `adaptive_anchors.py`, results CSVs, chart PNGs, README, and manifest are in conversation download `GelPy_AMP_v020_adaptive_anchor_full.zip`.

### Experimental rules

Native Chemi `float16` values cast to float64; never contrast-stretched or warped for signal integration. Band/shoulder exclusions derive from 20th-percentile (81-row) low-envelope profiles + threshold max(3 MAD noise,0.00038) + 3-row dilation + band ROIs with ±5 row margin. Filtered profiles only classify mask eligibility. All candidate anchor windows are 7 native rows, outside band masks and reserved controls; choose geometrically distributed initial five, expand into wide (>105 px) safe gaps to a maximum of seven; allow three minimum with explicit QC. Piecewise-linear lane baseline; optional guarded local adjustment: five nearest clean rows per flank within 40 pixels; 50% if two sides, 25% if one, baseline-only if none. Signed results and quality flags retained.

Use **same control masks** for matched fixed5 and adaptive5–7 fit, and same unchanged ROIs. Researcher-approved PHF1 99 ROIs; researcher-approved angled lane traces and **provisional** C01–C05 40 ROIs on 0007493.

## Matched geometrical controls

Median absolute residual per native intensity pixel:

| Blot | Controls | Fixed-five new masks | Adaptive 3–7 | Adaptive + guarded local |
|---|---:|---:|---:|---:|
| PHF1 | 87 | 0.0001544 | 0.0001613 | 0.0001338 |
| 0007493 | 56 | 0.0004172 | 0.0004101 | 0.0002401 |

RMS PHF1 0.0002589 / 0.0002602 / 0.0002501; 0007493 0.0015420 / 0.0013598 / 0.0011421 respectively. The matched adaptive *anchor-only* baseline did **not** consistently improve on fixed-five across both datasets. 21/87 PHF1 and 15/56 0007493 geometric control windows intersect signal-mask classifications; none are experimentally confirmed blanks, so control residuals are fallible proxies.

## Anchor coverage

Adaptive selected 5–6 anchors for each of nine PHF1 lanes and 5–6 for each of eight 0007493 lanes; 0007493 lane 1 had only four suitable fixed-five target anchors under the same holdout restrictions. All adaptive lane anchor coverage spans >=70% analysis region and all have >=3 anchors. These are **engineering QC goals**, not validated biochemical thresholds.

## Same-target protein band comparison

Spearman against historical five-anchor ROI values:
- PHF1: fixed-five refit 0.9223; adaptive 0.9224; adaptive+guarded 0.9199 (99 ROIs).
- 0007493: fixed-five refit 0.9428; adaptive 0.9659; guarded 0.9649 (40 provisional ROIs).

Do **not** interpret correlation as accuracy; historical anchors had different sample eligibility and training control exclusions.

### 0007493 targeted technical-duplicate CV (C01,C02,C05 all four pairs; C03 pairs 3/4 and 7/8)

| Model | Valid positive pair-band comparisons | Median CV |
|---|---:|---:|
| Historical five-anchor | 13/14 | 11.83% |
| New fixed5 with shared signal exclusions | 14/14 | 17.62% |
| Adaptive 3–7 anchor only | 14/14 | 19.58% |
| Adaptive + guarded local | 14/14 | 16.23% |

Different eligibility (13 vs 14) limits unpaired historical comparisons. Use paired CSV for fair comparisons. None of the new methods clearly beats the historical baseline's repeatability. In addition, 0007493 band ROIs remain provisional and dilution factors are unknown.

## Decision

**Do not replace established historical five-anchor model as default.** Keep experimental adaptive 3–7 model available only by deliberate opt-in with full QC and provenance. Signal-aware exclusion is a useful safety constraint, but the new interpolated baseline has **not** demonstrated a general improvement in true band measurements on both blots. Next: inspect difficult signal masks and anchors, prospectively validate on new image or known-negative controls; do not tune selection based on the validation blot's CV. The empirical evidence does not support a quantitative superiority claim.
