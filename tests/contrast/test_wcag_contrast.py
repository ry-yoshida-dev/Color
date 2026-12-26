import math

import numpy as np
import pytest

from color import WCAGContrast


def test_luminance_of_black_white_and_primaries() -> None:
    luminance = WCAGContrast.relative_luminance(
        [[0, 0, 0], [255, 255, 255], [255, 0, 0], [0, 255, 0], [0, 0, 255]]
    )
    np.testing.assert_allclose(luminance, [0.0, 1.0, 0.2126, 0.7152, 0.0722])


def test_luminance_uses_the_srgb_transfer_function() -> None:
    # 10 / 255 is below the 0.04045 threshold, so it is scaled linearly; 128 / 255 follows the power curve.
    np.testing.assert_allclose(
        WCAGContrast.relative_luminance([10, 10, 10]), 10 / 255 / 12.92
    )
    np.testing.assert_allclose(
        WCAGContrast.relative_luminance([128, 128, 128]),
        math.pow((128 / 255 + 0.055) / 1.055, 2.4),
    )


def test_contrast_ratio_range_symmetry_and_broadcasting() -> None:
    assert float(
        WCAGContrast.contrast_ratio([0, 0, 0], [255, 255, 255])
    ) == pytest.approx(21.0)
    assert float(
        WCAGContrast.contrast_ratio([90, 90, 90], [90, 90, 90])
    ) == pytest.approx(1.0)
    pairs = WCAGContrast.contrast_ratio(
        np.array([[255, 0, 0], [0, 0, 255]], dtype=np.uint8), [255, 255, 255]
    )
    assert pairs.shape == (2,)
    np.testing.assert_allclose(
        pairs, WCAGContrast.contrast_ratio([255, 255, 255], [[255, 0, 0], [0, 0, 255]])
    )
    np.testing.assert_allclose(pairs[:1], [3.998], atol=1e-3)


@pytest.mark.parametrize(
    ("colors", "error"),
    [
        ([[1, 2]], ValueError),
        ([[0.5, 0.5, 0.5]], TypeError),
        ([[0, 0, 256]], ValueError),
        ([[-1, 0, 0]], ValueError),
    ],
)
def test_invalid_colors_are_rejected(
    colors: list[list[float]], error: type[Exception]
) -> None:
    with pytest.raises(error):
        _ = WCAGContrast.relative_luminance(colors)
