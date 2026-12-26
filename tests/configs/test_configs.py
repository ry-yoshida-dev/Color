import numpy as np
import pytest
from dataclass_initializer import DataclassInitializer
from dictconfig_handler import DictConfigHandler
from omegaconf import DictConfig, OmegaConf

from color import CategoricalPalette, PalettePreset, ReadableTextColor
from color.container import Hex


def test_palette_from_a_preset_name() -> None:
    palette = DataclassInitializer.build(CategoricalPalette, {"preset": "okabe_ito"})
    assert palette == CategoricalPalette.from_preset(PalettePreset.OKABE_ITO)
    assert len(palette) == len(PalettePreset.OKABE_ITO.hex_colors)


def test_palette_from_custom_colors_in_yaml() -> None:
    yaml = "visualization:\n  palette:\n    colors: [{value: '#ff0000'}, {value: '#00FF00'}]\n"
    root = OmegaConf.create(yaml)
    assert isinstance(root, DictConfig)
    palette = DictConfigHandler(root).build_dataclass(
        CategoricalPalette, "visualization.palette"
    )
    assert palette.colors == (Hex(value="#ff0000"), Hex(value="#00FF00"))
    np.testing.assert_array_equal(palette.rgb, [[255, 0, 0], [0, 255, 0]])


def test_defaults_build_the_default_objects() -> None:
    assert DataclassInitializer.build(CategoricalPalette, {}) == CategoricalPalette()
    assert (
        CategoricalPalette().resolved_colors
        == CategoricalPalette.from_preset(PalettePreset.VIVID).resolved_colors
    )
    assert DataclassInitializer.build(ReadableTextColor, {}) == ReadableTextColor()


def test_readable_text_color_from_yaml() -> None:
    yaml = "label:\n  text_color:\n    dark: {value: '#000000'}\n    minimum_light_contrast: 4.5\n"
    root = OmegaConf.create(yaml)
    assert isinstance(root, DictConfig)
    chooser = DictConfigHandler(root).build_dataclass(
        ReadableTextColor, "label.text_color"
    )
    assert chooser.dark == Hex(value="#000000")
    assert chooser.light == ReadableTextColor().light
    assert chooser.minimum_light_contrast == 4.5


def test_invalid_configs_are_rejected() -> None:
    with pytest.raises(ValueError):
        _ = DataclassInitializer.build(CategoricalPalette, {"preset": "rainbow"})
    with pytest.raises(ValueError):
        _ = DataclassInitializer.build(
            CategoricalPalette, {"colors": [{"value": "red"}]}
        )
    with pytest.raises(ValueError):
        _ = DataclassInitializer.build(CategoricalPalette, {"hex_colors": ["#ff0000"]})
    with pytest.raises(ValueError):
        _ = DataclassInitializer.build(ReadableTextColor, {"unknown": 1})
    with pytest.raises(ValueError):
        _ = DataclassInitializer.build(ReadableTextColor, {"dark": {"value": "black"}})
