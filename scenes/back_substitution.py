"""Scene 5: solve the echelon system from the bottom row upward."""

from manim import (
    WHITE,
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Arrow,
    Create,
    FadeIn,
    FadeOut,
    Indicate,
    LaggedStart,
    Line,
    Matrix,
    MathTex,
    MovingCameraScene,
    ORIGIN,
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
X_COLOR = "#4388D8"
Y_COLOR = "#35B9C8"
Z_COLOR = "#9874DC"
GREEN = "#58D68D"

config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 30
config.background_color = NAVY


ROW_ECHELON = [["1", "1", "1", "6"], ["0", "-1", "1", "1"], ["0", "0", "1", "3"]]


def heading(text: str, y: float, size: int = 23, color: str = ACCENT) -> Text:
    return Text(text, font="Avenir Next", weight="BOLD", font_size=size, color=color).move_to([0, y, 0])


def make_matrix():
    matrix = Matrix(
        ROW_ECHELON,
        v_buff=0.76,
        h_buff=1.03,
        element_to_mobject_config={"font_size": 70},
        element_alignment_corner=ORIGIN,
        left_bracket="[",
        right_bracket="]",
    ).move_to([0, 0.2, 0])
    entries = matrix.get_entries()
    rows = [VGroup(*entries[i * 4 : (i + 1) * 4]) for i in range(3)]
    for r in range(3):
        for c in range(4):
            entries[r * 4 + c].set_color(CONSTANT if c == 3 else WHITE)
    brackets = VGroup(*matrix.get_brackets())
    divider_x = (max(entries[r * 4 + 2].get_right()[0] for r in range(3)) + min(entries[r * 4 + 3].get_left()[0] for r in range(3))) / 2
    divider = Line([divider_x, matrix.get_top()[1] - 0.08, 0], [divider_x, matrix.get_bottom()[1] + 0.08, 0])
    divider.set_stroke(CONSTANT, width=2.2, opacity=0.9)
    return entries, rows, brackets, divider


def outline(mob, color: str = ACCENT) -> SurroundingRectangle:
    return SurroundingRectangle(mob, color=color, buff=0.11, corner_radius=0.06, stroke_width=2)


def colored_equation(parts: list[str], font_size: int = 47, center=(1.15, 0.2, 0)) -> MathTex:
    """Build an equation with the established colors for x, y, and z."""
    equation = MathTex(*parts, font_size=font_size).move_to(center)
    colors = {"x": X_COLOR, "y": Y_COLOR, "z": Z_COLOR}
    for piece, part in zip(parts, equation):
        variable_piece = piece[1:] if piece.startswith("-") else piece
        part.set_color(colors.get(variable_piece, CONSTANT if piece.replace("-", "").isdigit() else WHITE))
    return equation


class BackSubstitution(MovingCameraScene):
    """Solve z, y, and x in that order, without checking the solution."""

    def construct(self) -> None:
        self.camera.background_color = NAVY
        title = heading("BACK SUBSTITUTION", 3.28, 28, WHITE)
        entries, rows, brackets, divider = make_matrix()
        matrix_group = VGroup(brackets, divider, *entries)
        self.play(Write(title), run_time=0.7, rate_func=smooth)
        self.play(Create(brackets), Create(divider), LaggedStart(*(Write(e) for e in entries), lag_ratio=0.035), run_time=1.7)
        bottom_focus = outline(rows[2], Z_COLOR)
        up_arrow = Arrow([4.45, -1.25, 0], [4.45, 1.18, 0], buff=0, color=ACCENT, stroke_width=3, max_tip_length_to_length_ratio=0.12)
        direction = Text("START AT BOTTOM", font="Avenir Next", font_size=17, weight="BOLD", color=MUTED).move_to([4.45, -1.68, 0])
        self.play(Create(bottom_focus), Create(up_arrow), FadeIn(direction), run_time=0.65)
        self.play(Indicate(entries[10], color=Z_COLOR, scale_factor=1.15), run_time=0.45)
        self.wait(3.5)  # Part 1: about 7 seconds.

        # Find z from the final row, then keep the value in a visible known-values area.
        self.play(
            matrix_group.animate.scale(0.73).move_to([-3.75, 0.2, 0]),
            FadeOut(bottom_focus), FadeOut(up_arrow), FadeOut(direction),
            run_time=0.8, rate_func=smooth,
        )
        bottom_focus = outline(rows[2], Z_COLOR)
        self.play(Create(bottom_focus), run_time=0.3)
        known_title = Text("KNOWN VALUES", font="Avenir Next", font_size=19, weight="BOLD", color=ACCENT).move_to([4.75, 2.45, 0])
        self.play(FadeIn(known_title), run_time=0.3)
        z_equation = colored_equation(["z", "=", "3"], font_size=52, center=[1.3, 0.25, 0])
        self.play(Write(z_equation), run_time=0.7)
        self.play(Indicate(z_equation[2], color=GREEN, scale_factor=1.2), run_time=0.45)
        self.play(z_equation.animate.scale(0.72).move_to([4.75, 1.68, 0]), FadeOut(bottom_focus), run_time=0.65, rate_func=smooth)
        self.wait(5.1)  # Part 2: about 8 seconds.

        # Solve -y + z = 1 using the known value z = 3.
        row2_focus = outline(rows[1], Y_COLOR)
        self.play(Create(row2_focus), run_time=0.35)
        y_steps = [
            colored_equation(["-y", "+", "z", "=", "1"]),
            colored_equation(["-y", "+", "3", "=", "1"]),
            colored_equation(["-y", "=", "1", "-", "3"]),
            colored_equation(["-y", "=", "-2"]),
            colored_equation(["y", "=", "2"], font_size=52),
        ]
        for step_index, step in enumerate(y_steps):
            self.play(FadeIn(step, shift=UP * 0.08) if step_index == 0 else FadeOut(y_steps[step_index - 1]), run_time=0.3)
            if step_index > 0:
                self.play(FadeIn(step, shift=UP * 0.08), run_time=0.3)
            if step_index == 4:
                self.play(Indicate(step, color=GREEN, scale_factor=1.06), run_time=0.45)
                self.play(step.animate.scale(0.72).move_to([4.75, 1.02, 0]), run_time=0.6, rate_func=smooth)
            else:
                self.wait(1.75)
        self.play(FadeOut(row2_focus), run_time=0.3)
        self.wait(4.95)  # Part 3: approximately 16 seconds.

        # Use y = 2 and z = 3 in the first row to solve for x.
        row1_focus = outline(rows[0], X_COLOR)
        self.play(Create(row1_focus), run_time=0.35)
        x_steps = [
            colored_equation(["x", "+", "y", "+", "z", "=", "6"]),
            colored_equation(["x", "+", "2", "+", "3", "=", "6"]),
            colored_equation(["x", "+", "5", "=", "6"]),
            colored_equation(["x", "=", "1"], font_size=52),
        ]
        for step_index, step in enumerate(x_steps):
            if step_index == 0:
                self.play(FadeIn(step, shift=UP * 0.08), run_time=0.3)
            else:
                self.play(FadeOut(x_steps[step_index - 1]), run_time=0.25)
                self.play(FadeIn(step, shift=UP * 0.08), run_time=0.3)
            if step_index == 3:
                self.play(Indicate(step, color=GREEN, scale_factor=1.06), run_time=0.45)
                self.play(step.animate.scale(0.72).move_to([4.75, 0.36, 0]), run_time=0.6, rate_func=smooth)
            else:
                self.wait(1.85)
        self.play(FadeOut(row1_focus), run_time=0.3)
        self.wait(2.8)  # Part 4: approximately 12 seconds.

        # Bring the three values together; verification belongs to the next scene.
        self.play(FadeOut(VGroup(*entries, brackets, divider, known_title, z_equation, *y_steps, *x_steps)), run_time=0.5)
        solution_label = heading("SOLUTION FOUND", 2.25, 27, ACCENT)
        answer_x = colored_equation(["x", "=", "1"], font_size=66, center=[-3.0, 0.1, 0])
        answer_y = colored_equation(["y", "=", "2"], font_size=66, center=[0, 0.1, 0])
        answer_z = colored_equation(["z", "=", "3"], font_size=66, center=[3.0, 0.1, 0])
        answers = VGroup(answer_x, answer_y, answer_z)
        self.play(FadeIn(solution_label, shift=DOWN * 0.12), LaggedStart(*(Write(item) for item in answers), lag_ratio=0.2), run_time=1.0)
        self.play(Indicate(answers, color=GREEN, scale_factor=1.04), run_time=0.5)
        self.wait(5.0)  # Part 5: about 7 seconds.

