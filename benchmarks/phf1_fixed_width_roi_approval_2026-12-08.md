# GelPy-AMP v0.2.0 — PHF1 ROI geometry approval

Status: **Researcher-approved ROI placement for PHF1 benchmark**, not a validated densitometry method or production release.

The researcher reviewed the fixed-width 99-region overlay and accepted its current placements as optimal given weak lane 9 signals and difficulty identifying faint bands.

## Approved geometry principles

- Preserve eleven retained consensus band candidates across nine lanes (99 ROIs); original four rejected candidates remain excluded.
- Maintain fixed horizontal lane extraction width (73 px) and consistent ROI height for each respective band across all nine lanes.
- Permit individual band center y-positions to shift between lanes to reflect migration, particularly in lanes 8–9.
- Retain provisional placement of lane 8 N06 at cropped Y=296, lane 9 N06 at Y=289; lane 8 N07 at Y=348, lane 9 N07 at Y=345; and lane 9 N14 at Y=630.
- For lane 9 N14, record weak-signal/low-confidence status; ROI approval does not imply positive band detection.
- Do not optimize ROI coordinates to maximize biological group differences.

## Outstanding checks

The approved positions are an experimental benchmark. Local curvature within bands remains an optional sensitivity test, not a required change before evaluating intensities. Background subtraction, original image polarity, detector response linearity, saturation, cross-blot normalization and integrated-intensity reliability still require validation. Preserve all original TIFFs, candidate tables and review records.

The complete generated ROI coordinate CSV and overlay remain in the conversation's exported `GelPy_AMP_v020_fixed_width_review.zip`; this note is not a replacement for that file.

Original TIFF SHA256: `06a3fb12a6e4f2bb8a958970afa06ab8726cc82cb298f91c21621c89e6ad147f`. Crop original XYXY `[400,600,1380,1450]`.
