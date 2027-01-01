import numpy as np
import pytest

from color.container import HSV, RGB_FLOAT, RGB_INT, Hex


def test_pure_red() -> None:
    color = HSV.from_rgb_int(RGB_INT(value=(255, 0, 0)))
    assert (color.h, color.s, color.v) == pytest.approx((0.0, 1.0, 1.0))


@pytest.mark.parametrize("value", [(0.0, 0.0, 1.5), (-0.1, 0.0, 0.0)])
def test_out_of_range_raises(value: tuple[float, float, float]) -> None:
    with pytest.raises(ValueError):
        _ = HSV(value=value)


@pytest.mark.parametrize(
    "value", [(12, 200, 90), (0, 0, 0), (255, 255, 255), (1, 2, 3)]
)
def test_round_trip_through_rgb_int(value: tuple[int, int, int]) -> None:
    color = RGB_INT(value=value)
    assert HSV.from_rgb_int(color).to_rgb_int == color


def test_float_conversion_is_exact() -> None:
    color = RGB_FLOAT(value=(0.3, 0.6, 0.9))
    assert HSV.from_rgb_float(color).to_rgb_float.value == pytest.approx(color.value)


def test_hex_conversions() -> None:
    color = HSV.from_hex(Hex(value="#00ff00"))
    assert color.h == pytest.approx(1 / 3)
    assert color.to_hex == Hex(value="#00ff00")


def test_wrong_channel_count_raises() -> None:
    with pytest.raises(ValueError, match="3 channels"):
        _ = HSV(value=np.zeros(4))


def test_gray_and_secondary_colors() -> None:
    gray = HSV.from_rgb_int(RGB_INT(value=(51, 51, 51)))
    assert (gray.s, gray.v) == pytest.approx((0.0, 0.2))
    # Cyan, half as bright: its hue is opposite to red.
    assert HSV(value=(0.5, 1.0, 0.4)).to_rgb_int == RGB_INT(value=(0, 102, 102))


def test_same_format_conversions_keep_the_value() -> None:
    color = HSV(value=(0.1, 0.2, 0.3))
    assert HSV.from_hsv(color) == color
    assert color.to_hsv is color
