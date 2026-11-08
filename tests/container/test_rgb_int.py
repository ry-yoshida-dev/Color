import numpy as np
import pytest

from color.container import RGB_FLOAT, RGB_INT, RGBA, Hex


def test_channels() -> None:
    color = RGB_INT(value=(1, 2, 3))
    assert (color.r, color.g, color.b) == (1, 2, 3)


def test_ndarray_channels_are_python_ints() -> None:
    color = RGB_INT(value=np.array([1, 2, 3], dtype=np.uint8))
    assert type(color.r) is int


@pytest.mark.parametrize("value", [(0, 0, 256), (-1, 0, 0)])
def test_out_of_range_raises(value: tuple[int, int, int]) -> None:
    with pytest.raises(ValueError):
        _ = RGB_INT(value=value)


def test_wrong_channel_count_raises() -> None:
    with pytest.raises(ValueError):
        _ = RGB_INT(value=np.array([1, 2, 3, 4]))


def test_conversions() -> None:
    color = RGB_INT(value=(51, 102, 255))
    assert color.to_hex == Hex(value="#3366ff")
    assert color.to_rgba(alpha=10) == RGBA(value=(51, 102, 255, 10))
    assert color.to_rgb_float.value == pytest.approx((0.2, 0.4, 1.0))
    assert color.to_rgb_int is color


def test_from_other_containers() -> None:
    assert RGB_INT.from_rgba(RGBA(value=(1, 2, 3, 4))) == RGB_INT(value=(1, 2, 3))
    assert RGB_INT.from_rgb_float(RGB_FLOAT(value=(1.0, 0.5, 0.0))) == RGB_INT(
        value=(255, 128, 0)
    )
    assert RGB_INT.from_hex(Hex(value="#0a0b0c")) == RGB_INT(value=(10, 11, 12))
