# GelPy-AMP 0.2.0: exploratory curved-band and tightened-ROI study

Status: experimental, not validated. GelPy lane detection and the original v0.1.0 baseline remain unchanged.

Original PHF1 crop: x=400..1380, y=600..1450; original 8-bit native values, no smoothing and no background correction.

## Curvature/migration

Compare each candidate's center against the median center in lanes 3–7. In lane 9, N08 moved up 14 px; N10 up 15 px; N15 up 15 px. N01 also shifts, while some other bands (N02/N04/N06/N09) do not, so fixed whole-lane offsets are insufficient. An additional unsmoothed within-strip diagnostic divides 73-px width into three narrow stripes for selected bands in lanes 7–9, showing typically 0–3 px transverse variation relative to the lane-wide center; not all local signals are well resolved.

## Tighter band regions

An exploratory half-prominence threshold between the two local brightness shoulders produces narrower candidate ROI boundaries, with overall median height 17 px (previous median 41 px). This is *not* a validated definition of integrated signal: weak tails can be excluded and shoulder pixels are not necessarily true background.

## Architecture requirement

1. Preserve per-lane GelPy x-centers.
2. Learn per-band y(x) centerlines using unsmoothed local intensity evidence, allowing lane-to-lane shifts and within-lane curvature.
3. For robust reference bands infer a smooth local migration field as an optional prior; never require all bands to shift identically and never force weak/absent bands into positive detections.
4. Construct curved/nonrectangular ROI masks on the original image without warping or resampling pixels.
5. Validate width against manually reviewed real band edges, model uncertainty and separately assess background.
6. Preserve contrast and saturation QC; no quantitative densitometry has been approved.

Reproducibility: the analysis conversation contains `GelPy_AMP_v020_curvature_review.zip` with overlay PNGs, CSV outputs, reproduction script, and README. No executable source has been merged to the validated engine.
