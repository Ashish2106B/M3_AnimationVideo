"""Scene 2: convert the three-equation system into an augmented matrix."""

from manim import (
    WHITE,
    LEFT,
    RIGHT,
    UP,
    Arrow,
    ORIGIN,
    Create,
    FadeIn,
    FadeOut,
    Indicate,
    LaggedStart,
    Line,
    Matrix,
    MathTex,
    MovingCameraScene,
    SurroundingRectangle,
    Text,
    ReplacementTransform,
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
VARIABLE_COLORS = {"x": X_COLOR, "y": Y_COLOR, "z": Z_COLOR}

config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 30
config.background_color = NAVY


TOKENS = (
    ["x", "+", "y", "+", "z", "=", "6"],
    ["2", "x", "+", "y", "+", "3", "z", "=", "13"],
    ["x", "+", "2", "y", "+", "z", "=", "8"],
)
MATRIX_VALUES = [["1", "1", "1", "6"], ["2", "1", "3", "13"], ["1", "2", "1", "8"]]
ROW_MAPPINGS = (
    [(0, 0), (2, 1), (4, 2), (6, 3)],
    [(0, 0), (3, 1), (5, 2), (8, 3)],
    [(0, 0), (2, 1), (4, 2), (7, 3)],
)


def make_equation(tokens: list[str], y: float, font_size: int, equals_x: float = 0.7) -> MathTex:
    """Create an equals-aligned equation row using Scene 1's variable colors."""
    equation = MathTex(*tokens, font_size=font_size)
    equals_index = tokens.index("=")
    for token, part in zip(tokens, equation):
        is_right_hand_constant = token == tokens[-1] and token.isdigit()
        part.set_color(VARIABLE_COLORS.get(token, CONSTANT_COLOR if is_right_hand_constant else WHITE))
    equation[equals_index].move_to([equals_x, y, 0])
    left = VGroup(*equation[:equals_index]).arrange(RIGHT, buff=0.07)
    right = VGroup(*equation[equals_index + 1 :]).arrange(RIGHT, buff=0.24)
    left.next_to(equation[equals_index], LEFT, buff=0.26)
    right.next_to(equation[equals_index], RIGHT, buff=0.26)
    return equation


class AugmentedMatrix(MovingCameraScene):
    """Show how a system of equations is organized as an augmented matrix."""

    def construct(self) -> None:
        self.camera.background_color = NAVY

        course_title = Text(
            "GAUSSIAN ELIMINATION",
            font_size=20,
            font="Avenir Next",
            weight="BOLD",
            color=MUTED,
        ).move_to([0, 3.38, 0])
        section_title = Text(
            "THE EQUATIONS",
            font_size=20,
            font="Avenir Next",
            weight="BOLD",
            color=ACCENT,
        ).move_to([0, 2.35, 0])

        # Part 1 — re-establish Scene 1's three rows and color assignments (0–8 s).
        equations = VGroup(
            make_equation(TOKENS[0], 0.85, 46),
            make_equation(TOKENS[1], 0.0, 46),
            make_equation(TOKENS[2], -0.85, 46),
        )
        self.play(FadeIn(course_title), FadeIn(section_title), run_time=0.55)
        self.play(
            LaggedStart(*(Write(row) for row in equations), lag_ratio=0.2),
            self.camera.frame.animate.scale(0.99),
            run_time=2.4,
            rate_func=smooth,
        )
        self.play(Indicate(equations, color=ACCENT, scale_factor=1.015), run_time=0.75)
        self.wait(4.3)

        # Prepare matrix targets at the right; keep only its brackets visible initially.
        self.play(
            equations.animate.scale(0.76).move_to([-3.35, 0, 0]),
            section_title.animate.set_opacity(0.65),
            run_time=0.85,
            rate_func=smooth,
        )

        matrix = Matrix(
            MATRIX_VALUES,
            v_buff=0.84,
            h_buff=1.12,
            element_to_mobject_config={"font_size": 100},
            element_alignment_corner=ORIGIN,
            left_bracket="[",
            right_bracket="]",
        ).move_to([2.4, 0, 0])
        entries = matrix.get_entries()
        for row in range(3):
            for column in range(4):
                entry = entries[row * 4 + column]
                entry.set_color(CONSTANT_COLOR if column == 3 else WHITE)

        left_bracket, right_bracket = matrix.get_brackets()
        rightmost_coefficient = max(entries[row * 4 + 2].get_right()[0] for row in range(3))
        leftmost_constant = min(entries[row * 4 + 3].get_left()[0] for row in range(3))
        divider_x = (rightmost_coefficient + leftmost_constant) / 2
        divider = Line([divider_x, 1.28, 0], [divider_x, -1.28, 0])
        divider.set_stroke(CONSTANT_COLOR, width=2.2, opacity=0.9)
        matrix_brackets = VGroup(left_bracket, right_bracket)

        # Part 2 — map each equation's coefficients and constant into a matrix row (8–20 s).
        self.play(Create(matrix_brackets), Create(divider), run_time=0.8)
        for row_index, mapping in enumerate(ROW_MAPPINGS):
            source_row = equations[row_index]
            row_focus = SurroundingRectangle(
                source_row,
                color=ACCENT,
                buff=0.12,
                corner_radius=0.08,
                stroke_width=1.5,
            )
            moving_terms = [source_row[source_index].copy() for source_index, _ in mapping]
            self.add(*moving_terms)
            self.play(
                Create(row_focus),
                FadeOut(source_row, shift=LEFT * 0.08),
                run_time=0.35,
            )
            transfers = [
                ReplacementTransform(moving_term, entries[row_index * 4 + target_column])
                for moving_term, (_, target_column) in zip(moving_terms, mapping)
            ]
            self.play(*transfers, FadeOut(row_focus), run_time=1.0)
            self.wait(0.2)

        matrix_entries = VGroup(*entries)
        matrix_heading = Text(
            "AUGMENTED MATRIX",
            font_size=21,
            font="Avenir Next",
            weight="BOLD",
            color=ACCENT,
        ).move_to([0, 2.62, 0])
        self.play(
            FadeOut(equations),
            FadeOut(section_title),
            matrix_entries.animate.shift(LEFT * 2.4),
            matrix_brackets.animate.shift(LEFT * 2.4),
            divider.animate.shift(LEFT * 2.4),
            FadeIn(matrix_heading),
            run_time=0.85,
            rate_func=smooth,
        )
        self.wait(4.0)

        # Part 3 — identify each coefficient column and the constants column (20–35 s).
        column_centers = [
            sum(entries[row * 4 + column].get_center()[0] for row in range(3)) / 3
            for column in range(4)
        ]
        column_labels = VGroup(
            MathTex("x", font_size=42, color=X_COLOR).move_to([column_centers[0], 1.82, 0]),
            MathTex("y", font_size=42, color=Y_COLOR).move_to([column_centers[1], 1.82, 0]),
            MathTex("z", font_size=42, color=Z_COLOR).move_to([column_centers[2], 1.82, 0]),
            Text(
                "Constants",
                font_size=16,
                font="Avenir Next",
                weight="BOLD",
                color=CONSTANT_COLOR,
            ).move_to([column_centers[3], 1.82, 0]),
        )
        column_colors = (X_COLOR, Y_COLOR, Z_COLOR, CONSTANT_COLOR)
        for column in range(4):
            column_entries = VGroup(*(entries[row * 4 + column] for row in range(3)))
            outline = SurroundingRectangle(
                column_entries,
                color=column_colors[column],
                buff=0.22,
                corner_radius=0.1,
                stroke_width=2,
            )
            self.play(FadeIn(column_labels[column]), Create(outline), run_time=0.55)
            self.play(Indicate(column_entries, color=column_colors[column], scale_factor=1.08), run_time=0.6)
            self.wait(1.9)
            self.play(FadeOut(outline), run_time=0.25)
        self.wait(1.8)

        # Part 4 — pair each matrix row with the original equation it represents (35–45 s).
        mini_equations = VGroup(
            make_equation(TOKENS[0], 0.84, 25, equals_x=-2.55),
            make_equation(TOKENS[1], 0.0, 25, equals_x=-2.55),
            make_equation(TOKENS[2], -0.84, 25, equals_x=-2.55),
        )
        original_label = Text(
            "ORIGINAL EQUATIONS",
            font_size=15,
            font="Avenir Next",
            weight="BOLD",
            color=MUTED,
        ).move_to([-3.55, 1.62, 0])
        self.play(
            matrix_entries.animate.shift(RIGHT * 0.9),
            matrix_brackets.animate.shift(RIGHT * 0.9),
            divider.animate.shift(RIGHT * 0.9),
            FadeOut(column_labels),
            run_time=0.8,
            rate_func=smooth,
        )
        self.play(FadeIn(original_label), LaggedStart(*(FadeIn(row) for row in mini_equations), lag_ratio=0.15), run_time=1.0)

        for row_index in range(3):
            row_cells = VGroup(*entries[row_index * 4 : row_index * 4 + 4])
            equation_frame = SurroundingRectangle(
                mini_equations[row_index],
                color=ACCENT,
                buff=0.12,
                corner_radius=0.08,
                stroke_width=1.4,
            )
            matrix_row_frame = SurroundingRectangle(
                row_cells,
                color=ACCENT,
                buff=0.05,
                corner_radius=0.08,
                stroke_width=1.5,
            )
            arrow = Arrow(
                [mini_equations[row_index].get_right()[0] + 0.08, mini_equations[row_index].get_center()[1], 0],
                [left_bracket.get_left()[0] - 0.1, entries[row_index * 4].get_center()[1], 0],
                buff=0,
                color=ACCENT,
                stroke_width=1.8,
                max_tip_length_to_length_ratio=0.25,
            )
            self.play(Create(equation_frame), Create(matrix_row_frame), Create(arrow), run_time=0.4)
            self.wait(0.9)
            self.play(FadeOut(equation_frame), FadeOut(matrix_row_frame), FadeOut(arrow), run_time=0.25)
        self.wait(1.2)
        self.play(
            FadeOut(mini_equations),
            FadeOut(original_label),
            matrix_entries.animate.shift(LEFT * 0.9),
            matrix_brackets.animate.shift(LEFT * 0.9),
            divider.animate.shift(LEFT * 0.9),
            run_time=0.8,
            rate_func=smooth,
        )
        self.wait(1.55)

        # Part 5 — hold the centered matrix and tee up the row-operations lesson (45–50 s).
        next_scene = Text(
            "Next: Elementary Row Operations",
            font_size=25,
            font="Avenir Next",
            weight="BOLD",
            color=WHITE,
        ).move_to([0, -2.2, 0])
        next_rule = Line(LEFT * 1.05, RIGHT * 1.05).move_to([0, -2.62, 0])
        next_rule.set_stroke(ACCENT, width=1.8, opacity=0.7)
        self.play(FadeIn(next_scene, shift=UP * 0.08), Create(next_rule), run_time=0.6)
        self.wait(3.7)
        self.play(*(FadeOut(mob) for mob in list(self.mobjects)), run_time=0.7)

