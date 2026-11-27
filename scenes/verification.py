"""Scene 6: verify the solution in all three original equations."""

from manim import (
    WHITE,
    DOWN,
    UP,
    Create,
    FadeIn,
    FadeOut,
    Indicate,
    LaggedStart,
    MathTex,
    MovingCameraScene,
    SurroundingRectangle,
    Text,
    VGroup,
    Write,
    config,
    smooth,
)


NAVY = "#071426"
MUTED = "#91A9C4"
ACCENT = "#64D9F5"
CONSTANT = "#E7C773"
GREEN = "#58D68D"
X_COLOR = "#4388D8"
Y_COLOR = "#35B9C8"
Z_COLOR = "#9874DC"

config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 30
config.background_color = NAVY


def colored_math(parts: list[str], font_size: int = 47, center=(0, 0, 0), rhs_only: bool = False) -> MathTex:
    expression = MathTex(*parts, font_size=font_size).move_to(center)
    colors = {"x": X_COLOR, "y": Y_COLOR, "z": Z_COLOR}
    equals_index = parts.index("=") if "=" in parts else -1
    for token, glyph in zip(parts, expression):
        gold_number = token.isdigit() and (not rhs_only or parts.index(token) > equals_index)
        glyph.set_color(colors.get(token, CONSTANT if gold_number else WHITE))
    return expression


def heading(text: str, y: float, size: int = 27, color: str = WHITE) -> Text:
    return Text(text, font="Avenir Next", weight="BOLD", font_size=size, color=color).move_to([0, y, 0])


def checkmark(y: float, size: int = 40):
    return MathTex(r"\checkmark", font_size=size, color=GREEN).move_to([4.35, y, 0])


class Verification(MovingCameraScene):
    """Substitute x=1, y=2, z=3 into the three original equations."""

    def construct(self) -> None:
        self.camera.background_color = NAVY
        title = heading("VERIFYING OUR SOLUTION", 3.25, 28)
        answer = colored_math(
            ["x", "=", "1", r"\quad", "y", "=", "2", r"\quad", "z", "=", "3"],
            font_size=61,
            center=(0, 0.35, 0),
        )
        self.play(Write(title), run_time=0.55, rate_func=smooth)
        self.play(LaggedStart(*(Write(part) for part in answer), lag_ratio=0.08), run_time=1.1)
        self.play(Indicate(answer, color=ACCENT, scale_factor=1.045), run_time=0.45)
        self.wait(2.9)  # Part 1: about 5 seconds.

        self.play(FadeOut(answer, shift=DOWN * 0.08), run_time=0.35)

        # Equation 1: x + y + z = 6; substitute 1, 2, and 3.
        eq1 = colored_math(["x", "+", "y", "+", "z", "=", "6"], 46, (0, 1.1, 0), rhs_only=True)
        sub1 = colored_math(["1", "+", "2", "+", "3", "=", "6"], 48, (0, 0.05, 0))
        result1 = colored_math(["6", "=", "6"], 54, (0, -1.2, 0))
        box1 = SurroundingRectangle(result1, color=GREEN, buff=0.14, corner_radius=0.07, stroke_width=2)
        tick1 = checkmark(-1.2)
        self.play(Write(eq1), run_time=0.55)
        self.wait(0.65)
        self.play(Write(sub1), run_time=0.55)
        self.wait(0.8)
        self.play(Write(result1), Create(box1), run_time=0.6)
        self.play(FadeIn(tick1, shift=UP * 0.08), Indicate(result1, color=GREEN, scale_factor=1.08), run_time=0.5)
        self.wait(4.0)  # Part 2: about 8 seconds.
        self.play(FadeOut(VGroup(eq1, sub1, result1, box1, tick1)), run_time=0.35)

        # Equation 2: show substitution, then evaluate the products.
        eq2 = colored_math(["2", "x", "+", "y", "+", "3", "z", "=", "13"], 44, (0, 1.38, 0), rhs_only=True)
        sub2 = colored_math(["2", "(", "1", ")", "+", "2", "+", "3", "(", "3", ")", "=", "13"], 43, (0, 0.42, 0))
        simp2 = colored_math(["2", "+", "2", "+", "9", "=", "13"], 45, (0, -0.48, 0))
        result2 = colored_math(["13", "=", "13"], 52, (0, -1.38, 0))
        box2 = SurroundingRectangle(result2, color=GREEN, buff=0.14, corner_radius=0.07, stroke_width=2)
        tick2 = checkmark(-1.38)
        self.play(Write(eq2), run_time=0.5)
        self.wait(0.45)
        self.play(Write(sub2), run_time=0.5)
        self.wait(0.6)
        self.play(Write(simp2), run_time=0.5)
        self.wait(0.65)
        self.play(Write(result2), Create(box2), run_time=0.55)
        self.play(FadeIn(tick2, shift=UP * 0.08), Indicate(result2, color=GREEN, scale_factor=1.08), run_time=0.5)
        self.wait(4.0)  # Part 3: about 8 seconds.
        self.play(FadeOut(VGroup(eq2, sub2, simp2, result2, box2, tick2)), run_time=0.35)

        # Equation 3: substitute y=2 and evaluate 2(2) as 4.
        eq3 = colored_math(["x", "+", "2", "y", "+", "z", "=", "8"], 44, (0, 1.38, 0), rhs_only=True)
        sub3 = colored_math(["1", "+", "2", "(", "2", ")", "+", "3", "=", "8"], 45, (0, 0.42, 0))
        simp3 = colored_math(["1", "+", "4", "+", "3", "=", "8"], 45, (0, -0.48, 0))
        result3 = colored_math(["8", "=", "8"], 52, (0, -1.38, 0))
        box3 = SurroundingRectangle(result3, color=GREEN, buff=0.14, corner_radius=0.07, stroke_width=2)
        tick3 = checkmark(-1.38)
        self.play(Write(eq3), run_time=0.5)
        self.wait(0.45)
        self.play(Write(sub3), run_time=0.5)
        self.wait(0.6)
        self.play(Write(simp3), run_time=0.5)
        self.wait(0.65)
        self.play(Write(result3), Create(box3), run_time=0.55)
        self.play(FadeIn(tick3, shift=UP * 0.08), Indicate(result3, color=GREEN, scale_factor=1.08), run_time=0.5)
        self.wait(3.2)  # Part 4: about 7 seconds.

        # Only now state the conclusion: each of the three original equations checked out.
        all_checks = VGroup(
            colored_math(["1", "+", "2", "+", "3", "=", "6"], 33, (0, 1.18, 0)),
            colored_math(["2", "(", "1", ")", "+", "2", "+", "3", "(", "3", ")", "=", "13"], 31, (0, 0.42, 0)),
            colored_math(["1", "+", "2", "(", "2", ")", "+", "3", "=", "8"], 33, (0, -0.34, 0)),
        )
        final_checks = VGroup(*[
            MathTex(r"\checkmark", font_size=30, color=GREEN).move_to([4.3, y, 0])
            for y in (1.18, 0.42, -0.34)
        ])
        solution_line = colored_math(
            ["x", "=", "1", ",", r"\quad", "y", "=", "2", ",", r"\quad", "z", "=", "3"],
            40,
            (0, -1.25, 0),
        )
        conclusion_title = heading("GAUSSIAN ELIMINATION", 2.75, 26)
        verified_label = heading("SOLUTION VERIFIED", -2.25, 25, GREEN)
        self.play(
            FadeOut(VGroup(title, eq3, sub3, simp3, result3, box3, tick3)),
            FadeIn(conclusion_title, shift=DOWN * 0.08),
            run_time=0.5,
        )
        self.play(LaggedStart(*(Write(row) for row in all_checks), lag_ratio=0.12), FadeIn(final_checks), Write(solution_line), run_time=1.1)
        self.play(FadeIn(verified_label, shift=UP * 0.08), Indicate(all_checks, color=GREEN, scale_factor=1.025), run_time=0.55)
        self.wait(4.2)  # Part 5: about 7 seconds.
        self.play(FadeOut(VGroup(conclusion_title, all_checks, final_checks, solution_line, verified_label)), run_time=0.6)

