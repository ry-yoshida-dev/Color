import numpy as np
import pytest

from color import TextColorChooser
from color.container import RGB_INT, Hex


def test_yellow_gets_dark_and_blue_or_red_get_light_text() -> None:
    chooser = TextColorChooser()
    text = chooser.for_backgrounds(
        np.array([[255, 210, 63], [61, 123, 255], [232, 69, 60]], dtype=np.uint8)
    )
    np.testing.assert_array_equal(
        text, [[20, 20, 24], [255, 255, 255], [255, 255, 255]]
    )
    assert text.dtype == np.uint8


def test_light_is_preferred_from_the_minimum_contrast() -> None:
    # White on #00c2a8 has a contrast of about 2.3, below 3, while dark text contrasts far more.
    teal = [[0, 194, 168]]
    np.testing.assert_array_equal(
        TextColorChooser().for_backgrounds(teal), [[20, 20, 24]]
    )
    np.testing.assert_array_equal(
        TextColorChooser(minimum_light_contrast=2.0).for_backgrounds(teal), [[255] * 3]
    )


def test_maximum_threshold_always_picks_the_higher_contrast() -> None:
    chooser = TextColorChooser(minimum_light_contrast=21.0)
    assert chooser.for_background(RGB_INT(value=(232, 69, 60))) == chooser.dark
    assert chooser.for_background(Hex(value="#000000")) == chooser.light


def test_shape_is_kept_and_custom_colors_are_used() -> None:
    chooser = TextColorChooser(dark=Hex(value="#000000"), light=Hex(value="#ffffee"))
    text = chooser.for_backgrounds(np.zeros((2, 3, 3), dtype=np.uint8))
    assert text.shape == (2, 3, 3)
    np.testing.assert_array_equal(text[0, :1], [[255, 255, 238]])
    assert bool(chooser.is_dark_on([255, 255, 255]))


def test_minimum_threshold_always_picks_light() -> None:
    chooser = TextColorChooser(minimum_light_contrast=1.0)
    assert chooser.for_background(Hex(value="#ffffff")) == chooser.light


@pytest.mark.parametrize("contrast", [0.99, 21.01])
def test_invalid_threshold_is_rejected(contrast: float) -> None:
    with pytest.raises(ValueError, match="minimum_light_contrast"):
        _ = TextColorChooser(minimum_light_contrast=contrast)
