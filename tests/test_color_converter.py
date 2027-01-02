import numpy as np
import pytest

from color import ColorConverter


def test_rgb_int_hex_round_trip() -> None:
    assert ColorConverter.RGB_INT2HEX((255, 128, 0)) == "#ff8000"
    assert ColorConverter.HEX2RGB_INT("#ff8000") == (255, 128, 0)


def test_hex_without_hash_is_accepted() -> None:
    assert ColorConverter.HEX2RGB_INT("00ff40") == (0, 255, 64)


@pytest.mark.parametrize("hex_color", ["#fff", "#1234567", ""])
def test_hex_with_wrong_length_raises(hex_color: str) -> None:
    with pytest.raises(ValueError):
        _ = ColorConverter.HEX2RGB_INT(hex_color)


def test_rgb_bgr_swap_round_trip() -> None:
    bgr = ColorConverter.RGB_INT2BGR_INT((1, 2, 3))
    assert bgr == (3, 2, 1)
    assert ColorConverter.BGR_INT2RGB_INT(bgr) == (1, 2, 3)


def test_float_conversions() -> None:
    assert ColorConverter.RGB_INT2RGB_FLOAT((255, 0, 51)) == pytest.approx(
        (1.0, 0.0, 0.2)
    )
    assert ColorConverter.RGB_INT2BGR_FLOAT((255, 0, 51)) == pytest.approx(
        (0.2, 0.0, 1.0)
    )
    assert ColorConverter.RGB_FLOAT2RGB_INT((1.0, 0.0, 0.2)) == (255, 0, 51)
    assert ColorConverter.BGR_FLOAT2RGB_INT((0.2, 0.0, 1.0)) == (255, 0, 51)


def test_float_conversions_scale_every_channel_by_255() -> None:
    assert ColorConverter.RGB_INT2RGB_FLOAT((51, 102, 204)) == pytest.approx(
        (0.2, 0.4, 0.8)
    )
    assert ColorConverter.RGB_INT2BGR_FLOAT((51, 102, 204)) == pytest.approx(
        (0.8, 0.4, 0.2)
    )
    assert ColorConverter.RGB_FLOAT2RGB_INT((0.2, 0.4, 1.0)) == (51, 102, 255)
    assert ColorConverter.RGB_FLOAT2RGB_INT((0.2, 1.0, 0.4)) == (51, 255, 102)
    assert ColorConverter.BGR_FLOAT2RGB_INT((0.2, 1.0, 0.4)) == (102, 255, 51)
    assert ColorConverter.GRAY_FLOAT2RGB_INT(0.4) == (102, 102, 102)


def test_gray_uses_bt601_weights() -> None:
    assert ColorConverter.RGB_INT2GRAY_INT((255, 255, 255)) == 255
    assert ColorConverter.RGB_INT2GRAY_INT((100, 0, 0)) == 29
    assert ColorConverter.RGB_INT2GRAY_FLOAT((0, 0, 0)) == pytest.approx(0.0)
    assert ColorConverter.RGB_INT2GRAY_FLOAT((0, 255, 0)) == pytest.approx(0.587)
    assert ColorConverter.GRAY_INT2RGB_INT(7) == (7, 7, 7)
    assert ColorConverter.GRAY_FLOAT2RGB_INT(1.0) == (255, 255, 255)


def test_ndarray_input() -> None:
    assert ColorConverter.RGB_INT2HEX(np.array([16, 32, 48])) == "#102030"
