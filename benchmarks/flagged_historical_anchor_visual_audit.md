# Historical anchor mask audit: PHF1 and 0007493

Reviewed **all 22 historical 7-row background anchors** flagged by the new signal mask, using archived native lane-mean intensity profiles and band ROIs (PHF1 approved, 0007493 boxes provisional with approved tracked centerlines). No ROI geometry or quantitative intensities modified. Reproduction code, 22-panel diagnostics (9 PHF1, 13 0007493), per-anchor and per-lane CSVs are in the conversation artifact `GelPy_AMP_flagged_anchor_audit.zip`.

## Diagnostic triage (not established ground truth)

- PHF1 9 flagged: 6 ROI-proximity, 1 positive raw profile threshold excursion, 2 profile-dilation-only.
- 0007493 13 flagged: 10 positive raw profile threshold excursions, 3 dilation-only.
- Visual profiles show PHF1 ~y453 regions between N08 and N09 and 0007493 ~y646 descending broad signal. Neither necessarily means true blank/true protein signal; mask flags alone are not proof of contamination.

## Controlled dilation-only sensitivity test

Held original signal threshold rule, ROI ±5-row exclusions and reserved background controls fixed; only reduced profile-peak mask dilation from ±3 native rows to ±1. Historical anchors flagged: PHF1 9 -> 7; 0007493 13 -> 10. Globally eligible 7-row anchor-center counts PHF1 1990 -> 2023; 0007493 1050 -> 1121. That recovers **five prior anchors**, but *not verified clean*. Several near C01's leading shoulder could be unsafe to reinstate. Therefore do **not** weaken the production exclusion margin or replace original five-anchor baseline.

This is a mask-eligibility diagnostic, **not** a new refitted-background CV/accuracy benchmark. Next task if continuing: add confidence/reason-code diagnostics for each background candidate, use original 3-row margin by default and require documented evidence for any manual override; do not tune selection to same-blot duplicate CV.
