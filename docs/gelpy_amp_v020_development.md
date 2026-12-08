# GelPy-AMP v0.2.0 — development specification

Status: **experimental; not validated or released**.

## Design decisions

- Keep the upstream GelPy lane detector untouched.
- Preserve `GelPy-AMP-v0.1.0` as the baseline.
- Retain the v0.1.0 fit-derived consensus candidate set and add a **second, independent image-profile discovery pass**.
- Detect candidates across all lanes, not from hand-selected B1/B2 coordinates. Preserve peaks unique to one condition; do not require majority presence to *measure* a reviewed candidate.
- Use molecular-weight and geometrical registration before applying the consensus across other blots.
- Treat B1/B2 identities as hypotheses until confirmed; don't equate absence of a fitted peak with zero intensity.
- Human approval is at the dataset band-map level, with exceptions flagged.

## First PHF1 exploratory benchmark

A separate prototype uses the same nine GelPy lane centers and the unmodified original TIFF. A local baseline removed with a Gaussian filter (sigma=40 px) from a smoothed line profile (sigma=4 px), then peak candidates are voted across lanes and de-duplicated from fit-derived consensus. It is **not** a modification of the upstream GelPy package or a validated numerical intensity measurement.

Observed provisional upper peaks in cropped-image coordinates: ~72 px (5/9 lanes; possibly a well-edge artifact), ~258 px (9/9 lanes; potential missing upper band). Additional image-profile modes at ~203 and ~330 px overlap the previous fit-derived consensus region and need joint review. Source-specific coordinates and classification are not biological band identities.

The independent upper-image pass currently uses 8-bit visualization pixel values; it must be ported to the native decoded signal with polarity handling before any quantitative claims or release.

## Validation gates before v0.2.0 release

1. Confirm native image polarity and remove edge/well artifacts.
2. Verify the candidate list on the original PHF1 TIFF in the same coordinate system.
3. Compare candidate bands against the historical manually reviewed band map, after correcting image registration.
4. Extend discovery to all molecular-weight regions, including weak and broad bands.
5. Test synthetic shifted and condition-specific bands without hand-picked anchors.
6. Verify repeatable outputs and regression protection of upstream lane detection.
7. Implement dataset-level proposal / approval records that are distinct from measurement outputs.

A candidate should not be promoted to a quantitative band until it passes the relevant review and QC gates.
