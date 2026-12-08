"""GelPy-AMP v0.2.0 experimental unsmoothed dark-trough discovery.

This module does not alter the upstream GelPy lane detector or fitter.
For native grayscale images it uses native pixel intensities directly.
For RGB images it averages the first three channels; no smoothing,
background subtraction, clipping or contrast stretching is applied.
Band intensities and biological identities are NOT inferred.
"""
from __future__ import annotations

from typing import Any
import numpy as np
from scipy.signal import find_peaks


def raw_vertical_profile(image: np.ndarray, x0: int = 0, x1: int | None = None) -> np.ndarray:
    """Mean raw grayscale intensity across columns for every row."""
    pixels = np.asarray(image)
    if pixels.ndim == 3 and pixels.shape[2] >= 3:
        pixels = pixels[:, :, :3].astype(np.float64).mean(axis=2)
    elif pixels.ndim == 2:
        pixels = pixels.astype(np.float64)
    else:
        raise ValueError(f"Unsupported image shape: {pixels.shape}")
    end = pixels.shape[1] if x1 is None else x1
    if not (0 <= x0 < end <= pixels.shape[1]):
        raise ValueError("Invalid horizontal limits")
    return pixels[:, x0:end].mean(axis=1)


def detect_dark_troughs(profile: np.ndarray, min_prominence: float = 1.0,
                        min_distance: int = 8) -> list[dict[str, Any]]:
    """Return unmodified-pixel trough positions, strengths and flanking maxima.

    Peak prominence/distance are candidate-selection criteria, not filters
    applied to the image. Neighboring maxima are segmentation suggestions
    only, not established background reference pixels.
    """
    p = np.asarray(profile, dtype=np.float64)
    if p.ndim != 1 or p.size < 3 or not np.all(np.isfinite(p)):
        raise ValueError("Expected finite 1-D profile of at least 3 pixels")
    ys, props = find_peaks(-p, prominence=min_prominence, distance=min_distance)
    maxima, _ = find_peaks(p)
    result = []
    for i, y in enumerate(ys):
        left, right = maxima[maxima < y], maxima[maxima > y]
        l = int(left[-1]) if len(left) else None
        r = int(right[0]) if len(right) else None
        result.append({"y": int(y), "intensity": float(p[y]),
                       "prominence": float(props["prominences"][i]),
                       "left_max_y": l, "right_max_y": r,
                       "boundary_incomplete": l is None or r is None})
    return result


def discover_in_thirds(image: np.ndarray, min_prominence: float = 1.0,
                       min_distance: int = 8) -> dict[str, list[dict[str, Any]]]:
    """Diagnostic cross-width recurrence check; not an inter-blot model."""
    w = image.shape[1]
    spans = {"full": (0, w), "left": (0, w // 3),
             "middle": (w // 3, 2 * w // 3), "right": (2 * w // 3, w)}
    return {name: detect_dark_troughs(raw_vertical_profile(image, a, b),
                                       min_prominence, min_distance)
            for name, (a, b) in spans.items()}
