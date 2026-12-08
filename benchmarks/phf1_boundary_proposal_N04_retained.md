# PHF1 v0.2.0 — reviewer decision and experimental ROI boundary pass

Reviewed input: `PHF1_consensus_review.json`; same original PHF1 TIFF SHA256 `06a3fb12a6e4f2bb8a958970afa06ab8726cc82cb298f91c21621c89e6ad147f`. Crop original XYXY: `400,600,1380,1450`.

## Review decisions

User explicitly changed N04 (cropped y=222) from **review** to **retain**. All other decisions are preserved.

Retained: N01, N02, N03, **N04**, N06, N07, N08, N09, N10, N14, N15 (11 candidates).
Rejected: N05, N11, N12, N13 (4 candidates).
No pending candidates; no biological identity labels were supplied.

## First experimental band ROI boundary pass

Using the unmodified original TIFF and original v0.1.0 GelPy nine-lane centers, per-lane raw unsmoothed grayscale profiles were calculated by averaging over the original 73-column strips. For each retained consensus candidate in each lane, the independently detected trough was used if available. Where not independently detected, the consensus y position was used as an **unverified geometric anchor**, explicitly flagged as such. Candidate ROI top and bottom borders were proposed from nearby raw-intensity maxima, searching within 3–24 pixels of the center without crossing half the spacing to neighboring consensus centers. Any overlapping ROI borders are clipped at the midpoint between centers. All decisions are provisional; background subtraction, peak fitting, and intensity quantification were not performed.

- 99 candidate band regions (11 × 9 lanes)
- 94 independently observed trough locations
- 5 consensus-only/unverified locations
- 48 broad ROI warnings (width >=42 px)
- Native pixels left unchanged; no smoothing or signal inversion
- Boundaries and center locations require reviewer approval; **not validated densitometry**.

This is an experimental benchmark. The full script, CSV, source-matched revised review JSON, and overlay figures are stored in the exported PHF1 v0.2.0 boundary review package from the analysis conversation. This GitHub note documents the experiment; it does not represent integration of that standalone script into the installed GelPy engine.

The original upstream lane detection code and GelPy-AMP v0.1.0 baseline remain unchanged.
