"""Starter scene. The full six-scene lesson will be built in a later step."""

from manim import BLUE_C, DOWN, WHITE, FadeIn, Scene, Text


class IntroScene(Scene):
    """A short visual check of the project's style and render settings."""

    def construct(self) -> None:
        self.camera.background_color = "#071426"
        title = Text(
            "Gaussian Elimination",
            font_size=56,
            color=WHITE,
            weight="BOLD",
        )
        subtitle = Text(
            "Solving three equations, step by step",
            font_size=30,
            color=BLUE_C,
        )
        subtitle.next_to(title, DOWN, buff=0.35)
        self.play(FadeIn(title, shift=DOWN * 0.2))
        self.play(FadeIn(subtitle))
        self.wait(2)
