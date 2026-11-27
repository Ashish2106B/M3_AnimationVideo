"""Scene 3: introduce the three elementary row operations."""

from manim import (
    WHITE,
    DOWN,
    LEFT,
    RIGHT,
    UP,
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
    ReplacementTransform,
    SurroundingRectangle,
    Text,
    Transform,
    VGroup,
    Write,
    config,
    smooth,
)


NAVY = "#071426"
MUTED = "#91A9C4"
ACCENT = "#64D9F5"
X_COLOR = "#4388D8"
Y_COLOR = "#35B9C8"
Z_COLOR = "#9874DC"
CONSTANT_COLOR = "#E7C773"
GREEN = "#58D68D"

config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 30
config.background_color = NAVY


def heading(text: str, y: float, size: int = 22, color: str = ACCENT) -> Text:
    return Text(
        text,
        font="Avenir Next",
        weight="BOLD",
        font_size=size,
        color=color,
    ).move_to([0, y, 0])


def make_matrix(rows: list[list[str]], center, font_size: int = 78, h_buff: float = 1.0):
    """Build an augmented matrix and return its row groups and divider."""
    matrix = Matrix(
        rows,
        v_buff=0.72,
        h_buff=h_buff,
        element_to_mobject_config={"font_size": font_size},
        element_alignment_corner=ORIGIN,
        left_bracket="[",
        right_bracket="]",
    ).move_to(center)
    entries = matrix.get_entries()
    row_groups = []
    column_count = len(rows[0])
    for r in range(len(rows)):
        row = VGroup(*entries[r * column_count : (r + 1) * column_count])
        row_groups.append(row)
        for c in range(column_count):
            entries[r * column_count + c].set_color(CONSTANT_COLOR if c == column_count - 1 else WHITE)

    brackets = matrix.get_brackets()
    coefficient_right = max(entries[r * column_count + column_count - 2].get_right()[0] for r in range(len(rows)))
    constants_left = min(entries[r * column_count + column_count - 1].get_left()[0] for r in range(len(rows)))
    divider_x = (coefficient_right + constants_left) / 2
    divider = Line([divider_x, matrix.get_top()[1] - 0.1, 0], [divider_x, matrix.get_bottom()[1] + 0.1, 0])
    divider.set_stroke(CONSTANT_COLOR, width=2, opacity=0.85)
    return matrix, row_groups, divider, VGroup(*brackets)


def row_focus(row: VGroup, color: str) -> SurroundingRectangle:
    return SurroundingRectangle(row, color=color, buff=0.13, corner_radius=0.07, stroke_width=2)


class RowOperations(MovingCameraScene):
    """Explain legal row operations before forward elimination begins."""

    def construct(self) -> None:
        self.camera.background_color = NAVY
        original = [["1", "1", "1", "6"], ["2", "1", "3", "13"], ["1", "2", "1", "8"]]
        matrix, rows, divider, brackets = make_matrix(original, [0, 0.15, 0], font_size=75, h_buff=0.98)
        title = heading("ELEMENTARY ROW OPERATIONS", 3.22, 28, WHITE)
        self.play(Write(title), run_time=0.75, rate_func=smooth)
        self.play(Create(brackets), Create(divider), LaggedStart(*(Write(r) for r in rows), lag_ratio=0.1), run_time=1.5)
        self.wait(1.55)  # Part 1: 4 seconds total.

        # 1. Interchange: animate complete horizontal rows as units.
        label1 = heading("1. Row Interchange", -2.38, 24)
        note1 = Text("The complete rows move together", font="Avenir Next", font_size=19, color=MUTED).move_to([0, -2.88, 0])
        focus1, focus2 = row_focus(rows[0], X_COLOR), row_focus(rows[1], Y_COLOR)
        notation1 = MathTex(r"R_1\leftrightarrow R_2", font_size=38, color=WHITE).move_to([0, -1.92, 0])
        self.play(Create(focus1), Create(focus2), FadeIn(label1), FadeIn(note1), run_time=0.6)
        self.play(Write(notation1), run_time=0.45)
        first_center, second_center = rows[0].get_center().copy(), rows[1].get_center().copy()
        self.play(
            rows[0].animate.move_to(second_center),
            rows[1].animate.move_to(first_center),
            focus1.animate.move_to(second_center),
            focus2.animate.move_to(first_center),
            run_time=1.3,
            rate_func=smooth,
        )
        self.play(Indicate(VGroup(*rows[:2]), color=ACCENT, scale_factor=1.02), run_time=0.55)
        self.wait(4.1)  # Part 2: about 7 seconds.
        self.play(FadeOut(VGroup(matrix, brackets, divider, *rows, focus1, focus2, notation1, label1, note1)), run_time=0.5)

        # 2. Scalar multiplication: every entry changes by the same non-zero factor.
        label2 = heading("2. Multiply a Row by a Non-Zero Number", 2.72, 23)
        op2 = MathTex(r"R_2\to 2R_2", font_size=40, color=WHITE).move_to([0, 1.9, 0])
        scalar_matrix, scalar_rows, scalar_divider, scalar_brackets = make_matrix([["1", "2", "3", "4"]], [0, 0.15, 0], font_size=86, h_buff=1.0)
        scalar_row = scalar_rows[0]
        scalar_focus = row_focus(scalar_row, ACCENT)
        nonzero = MathTex(r"2\ne 0", font_size=30, color=CONSTANT_COLOR).move_to([0, -1.35, 0])
        explanation = Text("The multiplier must not be zero", font="Avenir Next", font_size=20, color=MUTED).move_to([0, -1.82, 0])
        self.play(FadeIn(label2), Write(op2), run_time=0.7)
        self.play(Create(scalar_brackets), Create(scalar_divider), LaggedStart(*(Write(e) for e in scalar_row), lag_ratio=0.08), Create(scalar_focus), run_time=1.2)
        self.play(Write(nonzero), FadeIn(explanation), run_time=0.55)
        doubled = [MathTex(v, font_size=86, color=CONSTANT_COLOR if i == 3 else WHITE).move_to(scalar_row[i]) for i, v in enumerate(["2", "4", "6", "8"])]
        self.play(LaggedStart(*(ReplacementTransform(scalar_row[i], doubled[i]) for i in range(4)), lag_ratio=0.14), run_time=1.05)
        self.play(Indicate(VGroup(*doubled), color=ACCENT, scale_factor=1.06), run_time=0.45)
        self.wait(3.55)  # Part 3: about 8 seconds.
        self.play(FadeOut(VGroup(label2, op2, scalar_matrix, scalar_brackets, scalar_divider, scalar_row, scalar_focus, nonzero, explanation, *doubled)), run_time=0.5)

        # 3. Row replacement: keep the source row fixed and change only R2.
        label3 = heading("3. Add a Multiple of One Row to Another", 2.63, 22)
        op3 = MathTex(r"R_2\to R_2-2R_1", font_size=36, color=WHITE).move_to([0, 1.98, 0])
        self.play(FadeIn(label3), Write(op3), run_time=0.55)

        # The arithmetic is displayed as four aligned rows so every entry can be followed.
        row_tex = [
            MathTex(r"R_1=[1\quad 1\quad 1\mid 6]", font_size=39, color=WHITE),
            MathTex(r"R_2=[2\quad 1\quad 3\mid 13]", font_size=39, color=WHITE),
            MathTex(r"2R_1=[2\quad 2\quad 2\mid 12]", font_size=39, color=WHITE),
            MathTex(r"R_2-2R_1=[0\quad -1\quad 1\mid 1]", font_size=39, color=WHITE),
        ]
        row_tex[0].move_to([0, 1.24, 0])
        row_tex[1].move_to([0, 0.43, 0])
        row_tex[2].move_to([0, -0.47, 0])
        row_tex[3].move_to([0, -1.46, 0])
        row_tex[0][0].set_color(X_COLOR)
        row_tex[1][0].set_color(Y_COLOR)
        row_tex[2][0].set_color(X_COLOR)
        row_tex[3][0].set_color(GREEN)
        self.play(Write(row_tex[0]), Write(row_tex[1]), run_time=0.75)
        f1, f2 = row_focus(row_tex[0], X_COLOR), row_focus(row_tex[1], Y_COLOR)
        self.play(Create(f1), Create(f2), Write(row_tex[2]), run_time=0.8)
        self.play(Write(row_tex[3]), FadeOut(f2), FadeOut(f1), run_time=0.75)
        self.play(Indicate(row_tex[3], color=GREEN, scale_factor=1.025), run_time=0.45)
        self.wait(6.2)  # Part 4: about 9 seconds.
        self.play(FadeOut(VGroup(label3, op3, *row_tex)), run_time=0.45)

        # A schematic echelon shape: stars are still-unspecified entries, so this is not a solved matrix.
        goal_label = heading("THE GOAL: CREATE ZEROS BELOW LEADING ENTRIES", 2.68, 22)
        echelon, echelon_rows, echelon_divider, echelon_brackets = make_matrix(
            [[r"\star", r"\star", r"\star", r"\star"], ["0", r"\star", r"\star", r"\star"], ["0", "0", r"\star", r"\star"]],
            [0, 0.05, 0], font_size=62, h_buff=0.92,
        )
        # The three leading entries are simply marked as positions, not presented as a final solution.
        lead_dots = VGroup(*[
            MathTex(r"\star", font_size=62, color=ACCENT).move_to(echelon.get_entries()[i])
            for i in (0, 5, 10)
        ])
        zeros = VGroup(*[
            SurroundingRectangle(echelon.get_entries()[i], color=GREEN, buff=0.08, corner_radius=0.05, stroke_width=2)
            for i in (4, 8, 9)
        ])
        reminder = Text("Other entries are not solved yet", font="Avenir Next", font_size=18, color=MUTED).move_to([0, -2.12, 0])
        self.play(FadeIn(goal_label), Create(echelon_brackets), Create(echelon_divider), LaggedStart(*(Write(r) for r in echelon_rows), lag_ratio=0.1), run_time=1.35)
        self.play(Create(zeros), FadeIn(reminder), run_time=0.55)
        self.play(Indicate(zeros, color=GREEN, scale_factor=1.06), run_time=0.45)
        self.wait(1.65)  # Part 5: about 4 seconds.
        next_text = Text("Next: Forward Elimination", font="Avenir Next", font_size=25, weight="BOLD", color=WHITE).move_to([0, -2.8, 0])
        self.play(FadeIn(next_text, shift=UP * 0.1), run_time=0.45)
        self.wait(1.2)
        self.play(FadeOut(VGroup(title, goal_label, echelon, *echelon_rows, echelon_brackets, echelon_divider, zeros, lead_dots, reminder, next_text)), run_time=0.5)

