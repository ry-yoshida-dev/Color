import numpy as np
import pytest

from color.container import RGB_FLOAT, RGBA, Hex


@pytest.mark.parametrize("value", [(0.0, 0.0, 1.01), (-0.01, 0.0, 0.0)])
def test_out_of_range_raises(value: tuple[float, float, float]) -> None:
    with pytest.raises(ValueError):
        _ = RGB_FLOAT(value=value)


def test_conversions_round_to_nearest_integer() -> None:
    color = RGB_FLOAT(value=(1.0, 0.5, 0.0))
    assert color.to_hex == Hex(value="#ff8000")
    assert color.to_rgba(alpha=7) == RGBA(value=(255, 128, 0, 7))
    assert color.to_rgb_float is color


def test_from_hex_and_rgba() -> None:
    assert RGB_FLOAT.from_hex(Hex(value="#ff0000")).value == pytest.approx(
        (1.0, 0.0, 0.0)
    )
    assert RGB_FLOAT.from_rgba(RGBA(value=(0, 255, 0, 1))).value == pytest.approx(
        (0.0, 1.0, 0.0)
    )


def test_wrong_channel_count_raises() -> None:
    with pytest.raises(ValueError, match="3 channels"):
        _ = RGB_FLOAT(value=np.zeros(4))


def test_from_rgb_float_keeps_the_value() -> None:
    color = RGB_FLOAT(value=(0.1, 0.2, 0.3))
    assert RGB_FLOAT.from_rgb_float(color) == color
