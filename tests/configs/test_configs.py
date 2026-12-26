import numpy as np
import pytest
from dataclass_initializer import DataclassInitializer
from dictconfig_handler import DictConfigHandler
from omegaconf import DictConfig, OmegaConf

from color import (
    CategoricalPalette,
    PaletteConfig,
    PalettePreset,
    ReadableTextColor,
    ReadableTextColorConfig,
)
from color.container import Hex


def test_palette_from_a_preset_name() -> None:
    config = DataclassInitializer.build(PaletteConfig, {"preset": "okabe_ito"})
    assert config.build() == CategoricalPalette.from_preset(PalettePreset.OKABE_ITO)


def test_palette_from_custom_hex_colors_in_yaml() -> None:
    yaml = "visualization:\n  palette:\n    hex_colors: ['#ff0000', '#00FF00']\n"
    root = OmegaConf.create(yaml)
    assert isinstance(root, DictConfig)
    palette = (
        DictConfigHandler(root)
        .build_dataclass(PaletteConfig, "visualization.palette")
        .build()
    )
    np.testing.assert_array_equal(palette.rgb, [[255, 0, 0], [0, 255, 0]])


def test_defaults_build_the_default_objects() -> None:
    assert PaletteConfig().build() == CategoricalPalette.from_preset(
        PalettePreset.VIVID
    )
    chooser = ReadableTextColorConfig().build()
    default = ReadableTextColor()
    assert chooser.dark.to_rgb_int == default.dark.to_rgb_int
    assert chooser.light.to_rgb_int == default.light.to_rgb_int
    assert chooser.minimum_light_contrast == default.minimum_light_contrast


def test_readable_text_color_from_a_config() -> None:
    cfg = {"dark": "#000000", "minimum_light_contrast": 4.5}
    chooser = DataclassInitializer.build(ReadableTextColorConfig, cfg).build()
    assert chooser.dark == Hex(value="#000000")
    assert chooser.minimum_light_contrast == 4.5


def test_invalid_configs_are_rejected() -> None:
    with pytest.raises(ValueError):
        _ = DataclassInitializer.build(PaletteConfig, {"preset": "rainbow"})
    with pytest.raises(ValueError):
        _ = PaletteConfig(hex_colors=("red",)).build()
    with pytest.raises(ValueError):
        _ = DataclassInitializer.build(ReadableTextColorConfig, {"unknown": 1})
