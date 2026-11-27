"""Entry point for the Gaussian Elimination animation project."""

from manim import config

from scenes.introduction import Introduction as _Introduction


class Introduction(_Introduction):
    """Expose the scene locally so Manim's CLI can discover it in main.py."""

    pass


# Landscape Full HD output at the requested frame rate.
config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 30
config.background_color = "#071426"


__all__ = ["Introduction"]
