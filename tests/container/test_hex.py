import pytest

from color.container import RGB_FLOAT, RGB_INT, RGBA, Hex


def test_channels_accept_uppercase() -> None:
    color = Hex(value="#33669F")
    assert (color.r, color.g, color.b) == (0x33, 0x66, 0x9F)


@pytest.mark.parametrize("value", ["", "336699", "#fff", "#3366991", "#gg6699"])
def test_invalid_value_raises(value: str) -> None:
    with pytest.raises(ValueError):
        _ = Hex(value=value)


def test_round_trip_through_rgb_int() -> None:
    color = Hex(value="#336699")
    assert color.to_rgb_int == RGB_INT(value=(0x33, 0x66, 0x99))
    assert Hex.from_rgb_int(color.to_rgb_int) == color


def test_conversions() -> None:
    color = Hex(value="#ff0000")
    assert color.to_rgba(alpha=3) == RGBA(value=(255, 0, 0, 3))
    assert color.to_rgb_float.value == pytest.approx((1.0, 0.0, 0.0))
    assert color.to_hex is color
    assert Hex.from_rgba(RGBA(value=(0, 0, 255, 0))) == Hex(value="#0000ff")
    assert Hex.from_rgb_float(RGB_FLOAT(value=(0.0, 1.0, 0.0))) == Hex(value="#00ff00")
