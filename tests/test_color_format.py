import numpy as np
import pytest

from color import (
    ColorFormat,
    HexType,
    HsvFloatType,
    RgbaIntType,
    RgbFloatType,
    RgbIntType,
)
from color.container import HSV, RGB_FLOAT, RGB_INT, RGBA, Hex


@pytest.mark.parametrize(
    ("color", "expected"),
    [
        ("#aabbcc", ColorFormat.HEX),
        ((1, 2, 3), ColorFormat.RGB_INT),
        ((1.0, 0.5, 0.0), ColorFormat.RGB_FLOAT),
        ((1, 0.5, 0), ColorFormat.RGB_FLOAT),
        ((1, 2, 3, 4), ColorFormat.RGBA_INT),
        (np.array([10, 20, 30], dtype=np.int32), ColorFormat.RGB_INT),
        (np.array([0.1, 0.2, 0.3], dtype=np.float64), ColorFormat.RGB_FLOAT),
        (np.array([1, 2, 3, 4], dtype=np.uint8), ColorFormat.RGBA_INT),
    ],
)
def test_from_color_infers_format(color: object, expected: ColorFormat) -> None:
    assert ColorFormat.from_color(color) is expected


@pytest.mark.parametrize(
    "color",
    [(1, 2), (1.0, 2.0, 3.0, 4.0), np.zeros((2, 3)), np.zeros(4), None],
)
def test_from_color_rejects_unsupported_values(color: object) -> None:
    with pytest.raises(ValueError):
        _ = ColorFormat.from_color(color)


@pytest.mark.parametrize(
    ("color_format", "container_class"),
    [
        (ColorFormat.RGB_INT, RGB_INT),
        (ColorFormat.RGB_FLOAT, RGB_FLOAT),
        (ColorFormat.RGBA_INT, RGBA),
        (ColorFormat.HEX, Hex),
        (ColorFormat.HSV, HSV),
    ],
)
def test_container_class(color_format: ColorFormat, container_class: type) -> None:
    assert color_format.container_class is container_class


@pytest.mark.parametrize(
    ("color_format", "expected"),
    [
        (ColorFormat.RGB_INT, RgbIntType),
        (ColorFormat.RGB_FLOAT, RgbFloatType),
        (ColorFormat.RGBA_INT, RgbaIntType),
        (ColorFormat.HEX, HexType),
        (ColorFormat.HSV, HsvFloatType),
    ],
)
def test_type(color_format: ColorFormat, expected: object) -> None:
    assert color_format.type == expected
