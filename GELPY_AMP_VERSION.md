# GelPy-AMP v0.1.0 — Baseline

Status: **Unvalidated upstream baseline** (not an approved analysis release).

- Project name: GelPy-AMP
- Project version: 0.1.0
- Upstream project: https://github.com/ckarfusehr/gelpy
- Upstream commit: `dc7f9b06113255ed353baa23fe08950b1ff287bd`
- Baseline branch: `GelPy-AMP-v0.1.0`
- Date designated: 2026-12-04

## Intended validation

Benchmark the unmodified GelPy algorithms against the original nine-lane PHF1 and total-tau Western blot TIFF images, approved lane geometry, and 72 manually reviewed PHF1 band regions.

1. Verify installation and upstream tests.
2. Measure lane-center error and lane-boundary overlap.
3. Compare automatically identified peaks with approved band ROIs, especially B3a/B3b/B3/B3c.
4. Quantify raw and background-corrected signals; compare with reference measurements using stated methods.
5. Record all configuration parameters, code commits, manual interventions, and results.

No lane detection or densitometry accuracy claim is implied by this version designation.

The original upstream source files are unchanged in this version; this metadata file records the local project designation.
