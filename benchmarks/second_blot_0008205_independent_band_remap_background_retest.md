# 0008205 independent band remapping and background retest (GelPy-AMP v0.2.0)

Status: **experimental, new ROIs are not approved**. Source `0008205_01_Chemi.TIF`, native float16, raw pixels unaltered. Prior five Q-band ROIs are replaced for this analysis with a **new unsmoothed nine-lane consensus derived from this blot**, not PHF1 landmarks.

## Band discovery
Nine original lane centers kept at native x=151,202,251,297,345,392,435,481,529. For each lane, median of its 32-column signal over native y=250..995; SciPy find_peaks prominence 0.00018 and minimum separation 9; complete-linkage consensus 15 px, retained if peak cluster appears in ≥4 of lanes 1–7 within y=460..730. Seven consensus band candidates:
B01 y=489 (7/7 core lanes), B02 517 (7/7), B03 554 (7/7), B04 597 (4/7), B05 634 (7/7), B06 677 (7/7), B07 702 (7/7). Final lanes are aligned using relative shift of strongest B01 and per-band independent peak matches within 15 px of expected. All provisional ROIs have identical 32×12 pixel geometry per band/lane. Weak/non-detected local peaks flagged. Total 63 proposed regions; 50 detected, 8 weak, 5 consensus-only.

## Comparison retest
Newly rebuilt masks exclude the seven bands from baseline anchor training and local flanks. Original five 7-row anchor algorithm unchanged, with 50% local median residual blended at radius 18/28/40; full local at 18 for comparison. 72 geometric negative-proxy controls withheld from anchor training, not experimentally verified negative.

| Method | Median duplicate CV | Valid duplicate pairs / 28 | Median abs control residual/pixel |
|---|---:|---:|---:|
| Five-anchor baseline | 13.60% | 28 | 0.000095 |
| Hybrid 18px 50% | 6.19% | 18 | 0.000066 |
| Full local 18px 100% | 11.82% | 15 | 0.000023 |
| Hybrid 28px 50% | 6.50% | 18 | 0.000070 |
| Hybrid 40px 50% | 13.08% | 28 | 0.000070 |

Missing data are **not** proof of superior agreement: 18px hybrid median CV benefits from selection of eligible pairs. Of 18 matched eligible comparisons, baseline median CV ~9.94%, hybrid median ~6.19%, but median paired CV difference approximately +0.10 percentage points (heterogeneous effects). Weak B05/B06/B07 show larger CV than B01/B02.

## Decision
Second-blot geometry must be reviewed by researcher prior to final measurement approval, especially B04/B06/B07 and last two lanes. Do not promote 18px hybrid based on incomplete coverage. To evaluate methods fairly, compare matched ROIs with documented eligibility and independent controls; consider adaptive width but avoid optimizing solely on duplicate CV. The original user-approved PHF1 geometry remains unchanged. All per-pixel measurements are native float64 views of float16 TIFF; no display contrast/inversion used for integrals.

Exported complete reproducible package: `GelPy_AMP_v020_8205_band_remap_revalidation.zip` (algorithm script `reanalyze_8205.py`, 63 ROI CSV, unsmoothed all-peaks CSV, seven-band consensus CSV, measurements, controls, duplicate CV and visual overlays).