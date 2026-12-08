"""Regression checks for GelPy-AMP's unsmoothed raw-trough discovery."""
import numpy as np
from gelpy_amp.raw_troughs import detect_dark_troughs, raw_vertical_profile, discover_in_thirds


def test_two_dark_troughs_without_smoothing():
    p = np.array([4, 3, 2, 3, 4, 2, 1, 2, 3], dtype=float)
    assert [x["y"] for x in detect_dark_troughs(p, 0.5, 2)] == [2, 6]
    assert np.array_equal(p, np.array([4, 3, 2, 3, 4, 2, 1, 2, 3]))


def test_horizontal_average_not_smoothed():
    img = np.array([[4, 8, 12], [5, 9, 13], [3, 7, 11]], dtype=np.uint8)
    np.testing.assert_array_equal(raw_vertical_profile(img), [8, 9, 7])


def test_thirds_recover_common_minimum():
    p = np.array([8, 7, 3, 7, 8, 7, 3, 7, 8], dtype=np.uint8)
    image = np.repeat(p[:, None], 9, axis=1)
    results = discover_in_thirds(image, min_prominence=1, min_distance=2)
    for region in results:
        assert [v["y"] for v in results[region]] == [2, 6]
