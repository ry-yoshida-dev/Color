import hashlib

import numpy as np
import pytest

from color import CategoricalPalette, PalettePreset
from color.container import RGB_INT, Hex


@pytest.mark.parametrize("preset", list(PalettePreset))
def test_presets_hold_distinct_valid_colors(preset: PalettePreset) -> None:
    palette = CategoricalPalette.from_preset(preset)
    assert len(palette) == len(preset.hex_colors)
    assert (
        len(set(preset.hex_colors))
        == len(np.unique(palette.rgb, axis=0))
        == len(palette)
    )


def test_preset_sizes() -> None:
    assert [len(preset.hex_colors) for preset in PalettePreset] == [20, 8, 7, 10]


def test_keys_wrap_around_including_negative_ones() -> None:
    palette = CategoricalPalette.from_hex(["#ff0000", "#00ff00", "#0000ff"])
    assert palette.color_of(4) == RGB_INT(value=(0, 255, 0))
    assert palette.color_of(-1) == RGB_INT(value=(0, 0, 255))
    np.testing.assert_array_equal(
        palette.colors_of(np.array([0, 4, -1])), [[255, 0, 0], [0, 255, 0], [0, 0, 255]]
    )


def test_colors_of_keeps_the_key_shape() -> None:
    palette = CategoricalPalette.from_preset(PalettePreset.OKABE_ITO)
    colors = palette.colors_of(np.arange(6).reshape(2, 3))
    assert colors.shape == (2, 3, 3)
    assert colors.dtype == np.uint8
    assert palette.colors_of([]).shape == (0, 3)


def test_colors_of_rejects_non_integer_keys() -> None:
    with pytest.raises(TypeError, match="integers"):
        _ = CategoricalPalette.from_preset(PalettePreset.VIVID).colors_of(
            np.array([0.5])
        )


def test_rgb_is_read_only_cached_and_matches_colors() -> None:
    palette = CategoricalPalette.from_colors(
        [Hex(value="#102030"), RGB_INT(value=(1, 2, 3))]
    )
    assert palette.colors == (Hex(value="#102030"), Hex(value="#010203"))
    np.testing.assert_array_equal(palette.rgb, [[16, 32, 48], [1, 2, 3]])
    assert palette.rgb is palette.rgb
    with pytest.raises(ValueError):
        palette.rgb[0, 0] = 0


def test_custom_colors_replace_the_preset() -> None:
    palette = CategoricalPalette(
        preset=PalettePreset.OKABE_ITO, colors=(Hex(value="#ff0000"),)
    )
    assert palette.resolved_colors == (Hex(value="#ff0000"),)
    assert len(palette) == 1
    assert CategoricalPalette(preset=PalettePreset.BRIGHT).resolved_colors == tuple(
        Hex(value=value) for value in PalettePreset.BRIGHT.hex_colors
    )


def test_identifier_colors_are_stable_and_spread() -> None:
    palette = CategoricalPalette.from_preset(PalettePreset.VIVID)
    # BLAKE2b is fixed, unlike Python's salted hash, so the color of an identifier never changes between runs.
    expected = int.from_bytes(
        hashlib.blake2b(b"track-7", digest_size=8).digest(), "big"
    ) % len(palette)
    assert palette.color_of_id("track-7") == palette.color_of(expected)
    assert len(
        {palette.color_of_id(f"id-{index}").to_hex.value for index in range(200)}
    ) == len(palette)


def test_empty_or_invalid_custom_colors_are_rejected() -> None:
    with pytest.raises(ValueError, match="at least one"):
        _ = CategoricalPalette.from_hex([])
    with pytest.raises(ValueError, match="at least one"):
        _ = CategoricalPalette.from_colors([])
    with pytest.raises(ValueError):
        _ = CategoricalPalette.from_hex(["red"])
