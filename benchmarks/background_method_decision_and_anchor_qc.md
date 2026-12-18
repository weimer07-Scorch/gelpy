# GelPy-AMP v0.2.0 — Background correction decision and QC implementation

**Decision (2026-12-18):** The previously established five-anchor lane background estimate remains the quantitative **reference** for continuity. The signal-aware exclusion is now an **explainable QC diagnostic** instead of an automatic trigger for replacing anchors. Neither the adaptive 3–7 anchors nor one-sided guarded corrections has shown consistently superior band repeatability on both PHF1 and 0007493. There is insufficient negative-control or dilution ground truth to claim absolute accuracy of ANY background method.

## Implemented

- `src/gelpy/amp_anchor_qc.py`: structured clean/soft/hard anchor reason codes and lane-level status. QC does not alter raw pixels, band ROIs, anchor locations, or intensity measurements.
- `tests/amp/test_anchor_qc.py`: eight unit tests. A corresponding local version passed all 8 tests. Full GelPy CLI integration/CI has not run.
- Complete reproducible native-image ablation and tables available as conversation file `GelPy_AMP_v020_background_QC_decision.zip`. It also includes the exact historical anchor positions and prior corrected lane paths.

Across 85 historical anchor windows, 63 pass current signal-mask QC; 10 have soft proximity/dilation warnings; 12 have direct profile excursions (hard QC warnings). As a **counterfactual stress test, not recommended replacement**, we moved only hard-flagged anchors to the closest fully eligible 7-row window within 40px, maintaining >=14px from other anchors and excluding held-out controls. Eight were relocated; four lacked any safe alternative and stayed flagged. PHF1 therefore had no replacements; 0007493 had eight.

On geometric pseudo-controls (median abs residual):
- PHF1 87: historical 0.00013736, hard-replacement 0.00013736.
- 0007493 56: historical 0.00056329, hard-replacement 0.00045843; **RMS worsened** 0.0014550 -> 0.0016468.
- Unflagged controls: PHF1 66 historical/replacement 0.00010742; 0007493 41 historical 0.00040237, replacement 0.00031818.

On the 0007493 researcher-selected technical duplicate pair-band set: same 13 positive eligible comparisons, historical median CV **11.83%**, replacement **14.72%**. A weak C03 lane4 signed measurement changed -0.221 -> +0.187, showing material sensitivity and precluding claims of improvement.

**Release policy:** preserve historical baseline, report contamination reason codes and lane QC alongside band values, do not automatically replace hard flags, and leave adaptive/hybrid method opt-in experimental for sensitivity. A numerical result from a flagged lane must not be called validated. All 0007493 band ROIs remain provisional, though lane paths were approved. Geometric controls are not verified blanks.

More work on these same two blots without independent controls risks overfitting. The current development step finalizes the background *method selection and QC policy*, **not** the absolute accuracy of western-blot background subtraction.