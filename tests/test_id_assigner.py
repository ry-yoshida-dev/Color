import numpy as np

from color import ColorConverter, IdColorAssigner


def test_color_is_stable_per_id() -> None:
    mapper = IdColorAssigner()
    assert mapper.get_rgb_int_color("a") == mapper.get_rgb_int_color("a")
    assert set(mapper.color_dict) == {"a"}


def test_seeded_generator_is_reproducible() -> None:
    first = IdColorAssigner(random_generator=np.random.default_rng(0))
    second = IdColorAssigner(random_generator=np.random.default_rng(0))
    assert first.get_rgb_int_color("a") == second.get_rgb_int_color("a")


def test_channels_are_python_ints_in_range() -> None:
    mapper = IdColorAssigner(random_generator=np.random.default_rng(1))
    for index in range(50):
        color = mapper.get_rgb_int_color(str(index))
        assert all(type(channel) is int and 0 <= channel <= 255 for channel in color)


def test_hex_and_bgr_share_the_assigned_color() -> None:
    mapper = IdColorAssigner(random_generator=np.random.default_rng(42))
    rgb = mapper.get_rgb_int_color("x")
    assert ColorConverter.HEX2RGB_INT(mapper.get_hex_color("x")) == rgb
    assert mapper.get_bgr_int_color("x") == ColorConverter.RGB_INT2BGR_INT(rgb)
