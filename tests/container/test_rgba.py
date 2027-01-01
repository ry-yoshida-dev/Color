import numpy as np
import pytest

from color.container import RGB_FLOAT, RGB_INT, RGBA, Hex


def test_channels() -> None:
    color = RGBA(value=(1, 2, 3, 4))
    assert (color.r, color.g, color.b, color.alpha) == (1, 2, 3, 4)


def test_out_of_range_raises() -> None:
    with pytest.raises(ValueError):
        _ = RGBA(value=(0, 0, 0, 256))


def test_wrong_channel_count_raises() -> None:
    with pytest.raises(ValueError):
        _ = RGBA(value=np.array([0, 0, 0]))


def test_conversions_drop_alpha() -> None:
    color = RGBA(value=(255, 0, 0, 10))
    assert color.to_rgb_int == RGB_INT(value=(255, 0, 0))
    assert color.to_hex == Hex(value="#ff0000")
    assert color.to_rgb_float.value == pytest.approx((1.0, 0.0, 0.0))
    assert color.to_rgba is color


def test_from_other_containers_with_alpha() -> None:
    assert RGBA.from_rgb_int(RGB_INT(value=(1, 2, 3)), alpha=9) == RGBA(
        value=(1, 2, 3, 9)
    )
    assert RGBA.from_hex(Hex(value="#010203")) == RGBA(value=(1, 2, 3, 255))
    assert RGBA.from_rgb_float(RGB_FLOAT(value=(0.0, 0.0, 1.0)), alpha=0) == RGBA(
        value=(0, 0, 255, 0)
    )


def test_from_rgba_keeps_alpha() -> None:
    color = RGBA(value=(1, 2, 3, 4))
    assert RGBA.from_rgba(color) == color
