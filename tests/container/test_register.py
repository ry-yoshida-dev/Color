import dataclasses

import numpy as np
import pytest

from color import ColorContainer
from color.container import RGB_FLOAT, RGB_INT, RGBA, Hex
from color.types import ColorType


@pytest.mark.parametrize(
    ("color", "container_class"),
    [
        ("#00ff40", Hex),
        ((10, 20, 30), RGB_INT),
        ((0.1, 0.2, 0.3), RGB_FLOAT),
        ((1, 2, 3, 128), RGBA),
        (np.array([10, 20, 30], dtype=np.uint8), RGB_INT),
    ],
)
def test_register_dispatches_by_format(color: ColorType, container_class: type) -> None:
    assert type(ColorContainer.register(color)) is container_class


def test_register_validates_channels() -> None:
    with pytest.raises(ValueError):
        _ = ColorContainer.register((10, 20, 300))


def test_containers_are_immutable() -> None:
    color = RGB_INT(value=(1, 2, 3))
    with pytest.raises(dataclasses.FrozenInstanceError):
        color.value = (4, 5, 6)  # type: ignore[misc]  # pyright: ignore[reportAttributeAccessIssue]


@pytest.mark.parametrize("container_class", [RGB_INT, RGB_FLOAT, RGBA, Hex])
def test_create_random_round_trips_through_rgb_int(
    container_class: type[RGB_INT] | type[RGB_FLOAT] | type[RGBA] | type[Hex],
) -> None:
    color = container_class.create_random()
    assert container_class.from_rgb_int(color.to_rgb_int).to_rgb_int == color.to_rgb_int
