import math

import pytest

from color import ColorConverter, RatioColorMapper


@pytest.mark.parametrize(
    ("ratio", "expected"),
    [
        (0.0, (139, 0, 0)),
        (0.05, (139, 0, 0)),
        (0.1, (178, 34, 34)),
        (0.95, (0, 206, 209)),
        (1.0, (0, 206, 209)),
    ],
)
def test_default_bins(ratio: float, expected: tuple[int, int, int]) -> None:
    assert RatioColorMapper().get_rgb_int_color(ratio) == expected


def test_bgr_is_swapped_rgb() -> None:
    mapper = RatioColorMapper()
    rgb = mapper.get_rgb_int_color(0.2)
    assert mapper.get_bgr_int_color(0.2) == ColorConverter.RGB_INT2BGR_INT(rgb)


def test_custom_colors_split_range_evenly() -> None:
    mapper = RatioColorMapper(colors=[(0, 0, 0), (255, 255, 255)])
    assert mapper.get_rgb_int_color(0.49) == (0, 0, 0)
    assert mapper.get_rgb_int_color(0.5) == (255, 255, 255)
    assert mapper.get_rgb_int_color(1.0) == (255, 255, 255)


@pytest.mark.parametrize("ratio", [-0.01, -0.2, 1.01, math.nan])
def test_ratio_outside_unit_interval_raises(ratio: float) -> None:
    with pytest.raises(ValueError):
        _ = RatioColorMapper().get_rgb_int_color(ratio)


def test_empty_colors_raise() -> None:
    with pytest.raises(ValueError):
        _ = RatioColorMapper(colors=[])
