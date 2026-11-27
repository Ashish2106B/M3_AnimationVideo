"""Scene 4: use forward elimination to reach row echelon form."""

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

config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 30
config.background_color = NAVY


ORIGINAL = [["1", "1", "1", "6"], ["2", "1", "3", "13"], ["1", "2", "1", "8"]]
AFTER_FIRST = [["1", "1", "1", "6"], ["0", "-1", "1", "1"], ["1", "2", "1", "8"]]
AFTER_SECOND = [["1", "1", "1", "6"], ["0", "-1", "1", "1"], ["0", "1", "0", "2"]]
ECHELON = [["1", "1", "1", "6"], ["0", "-1", "1", "1"], ["0", "0", "1", "3"]]


def heading(text: str, y: float, size: int = 22, color: str = ACCENT) -> Text:
    return Text(text, font="Avenir Next", weight="BOLD", font_size=size, color=color).move_to([0, y, 0])


def make_matrix(values: list[list[str]], center=(0, 0.25, 0), font_size: int = 70):
    """Create an augmented matrix, returning its live entries and divider."""
    mat = Matrix(
        values,
        v_buff=0.76,
        h_buff=1.03,
        element_to_mobject_config={"font_size": font_size},
        element_alignment_corner=ORIGIN,
        left_bracket="[",
        right_bracket="]",
    ).move_to(center)
    entries = mat.get_entries()
    rows = [VGroup(*entries[r * 4 : (r + 1) * 4]) for r in range(3)]
    for r in range(3):
        for c in range(4):
            entries[r * 4 + c].set_color(CONSTANT if c == 3 else WHITE)
    brackets = VGroup(*mat.get_brackets())
    right_coeff = max(entries[r * 4 + 2].get_right()[0] for r in range(3))
    left_constant = min(entries[r * 4 + 3].get_left()[0] for r in range(3))
    x_divider = (right_coeff + left_constant) / 2
    divider = Line([x_divider, mat.get_top()[1] - 0.08, 0], [x_divider, mat.get_bottom()[1] + 0.08, 0])
    divider.set_stroke(CONSTANT, width=2.2, opacity=0.9)
    return mat, entries, rows, brackets, divider


def outline(mob, color: str, buff: float = 0.1) -> SurroundingRectangle:
    return SurroundingRectangle(mob, color=color, buff=buff, corner_radius=0.06, stroke_width=2)


def replace_row(scene: MovingCameraScene, entries: list, row_number: int, new_values: list[str], font_size: int = 70) -> list:
    """Animate only one target row into its new entries and preserve the live references."""
    updated = list(entries)
    old_row = []
    targets = []
    for col, value in enumerate(new_values):
        old_row.append(entries[row_number * 4 + col])
        target = MathTex(value, font_size=font_size, color=CONSTANT if col == 3 else WHITE)
        target.move_to(entries[row_number * 4 + col])
        targets.append(target)
        updated[row_number * 4 + col] = target
    scene.play(FadeOut(VGroup(*old_row), shift=DOWN * 0.05), run_time=0.28)
    scene.play(LaggedStart(*(FadeIn(target, shift=UP * 0.05) for target in targets), lag_ratio=0.08), run_time=0.52, rate_func=smooth)
    return updated


class ForwardElimination(MovingCameraScene):
    """Show the exact row operations that produce row echelon form."""

    def construct(self) -> None:
        self.camera.background_color = NAVY
        title = heading("FORWARD ELIMINATION", 3.28, 28, WHITE)
        matrix, entries, rows, brackets, divider = make_matrix(ORIGINAL)
        self.play(Write(title), run_time=0.7, rate_func=smooth)
        self.play(
            Create(brackets), Create(divider),
            LaggedStart(*(Write(entry) for entry in entries), lag_ratio=0.035),
            run_time=1.8,
        )
        pivot1 = outline(entries[0], ACCENT, 0.09)
        pivot_note = Text(
            "Pivot: the leading number used to eliminate entries below it",
            font="Avenir Next", font_size=20, color=MUTED,
        ).move_to([0, -2.45, 0])
        self.play(Create(pivot1), FadeIn(pivot_note), run_time=0.65)
        self.play(Indicate(entries[0], color=ACCENT, scale_factor=1.15), run_time=0.5)
        self.wait(6.35)  # Part 1: 10 seconds.

        # R2 <- R2 - 2R1. Source R1 and target R2 are outlined separately.
        self.play(FadeOut(pivot1), FadeOut(pivot_note), run_time=0.35)
        op1 = MathTex(r"R_2\to R_2-2R_1", font_size=38, color=WHITE).move_to([0, 2.2, 0])
        source1, target1 = outline(rows[0], "#4388D8"), outline(rows[1], "#35B9C8")
        self.play(Write(op1), Create(source1), Create(target1), run_time=0.65)
        first_calc = MathTex(
            r"[2,1,3\mid13]-2[1,1,1\mid6]", font_size=38, color=WHITE,
        ).move_to([0, -2.15, 0])
        second_calc = MathTex(
            r"[2,1,3\mid13]-[2,2,2\mid12]", font_size=38, color=WHITE,
        ).move_to(first_calc)
        result1 = MathTex(r"[0,-1,1\mid1]", font_size=40, color=GREEN).move_to(first_calc)
        self.play(Write(first_calc), run_time=0.8)
        self.wait(2.2)
        self.play(FadeOut(first_calc), FadeIn(second_calc), run_time=0.4)
        self.wait(1.7)
        self.play(FadeOut(second_calc), FadeIn(result1), run_time=0.4)
        self.wait(2.0)
        entries = replace_row(self, entries, 1, AFTER_FIRST[1])
        rows[1] = VGroup(*entries[4:8])
        self.play(FadeOut(source1), FadeOut(target1), FadeOut(op1), FadeOut(result1), run_time=0.4)
        self.wait(7.95)  # Hold the changed row long enough to read the result.

        # R3 <- R3 - R1. R1 remains the source; only R3 is transformed.
        op2 = MathTex(r"R_3\to R_3-R_1", font_size=38, color=WHITE).move_to([0, 2.2, 0])
        source2, target2 = outline(rows[0], "#4388D8"), outline(rows[2], "#9874DC")
        self.play(Write(op2), Create(source2), Create(target2), run_time=0.65)
        calc2 = MathTex(r"[1,2,1\mid8]-[1,1,1\mid6]", font_size=38, color=WHITE).move_to([0, -2.15, 0])
        result2 = MathTex(r"[0,1,0\mid2]", font_size=40, color=GREEN).move_to(calc2)
        self.play(Write(calc2), run_time=0.8)
        self.wait(3.0)
        self.play(FadeOut(calc2), FadeIn(result2), run_time=0.4)
        self.wait(2.0)
        entries = replace_row(self, entries, 2, AFTER_SECOND[2])
        rows[2] = VGroup(*entries[8:12])
        self.play(FadeOut(source2), FadeOut(target2), FadeOut(op2), FadeOut(result2), run_time=0.4)
        first_column_zeros = VGroup(outline(entries[4], GREEN, 0.08), outline(entries[8], GREEN, 0.08))
        self.play(Create(first_column_zeros), run_time=0.4)
        self.play(Indicate(first_column_zeros, color=GREEN, scale_factor=1.05), run_time=0.45)
        self.wait(8.8)  # Part 3: 17 seconds.
        self.play(FadeOut(first_column_zeros), run_time=0.25)

        # The second pivot is -1; add R2 to R3 to remove the 1 below it.
        pivot2 = outline(entries[5], ACCENT, 0.09)
        explain2 = Text("Second pivot: -1. Eliminate the 1 below it.", font="Avenir Next", font_size=20, color=MUTED).move_to([0, -2.42, 0])
        self.play(Create(pivot2), FadeIn(explain2), run_time=0.45)
        self.play(Indicate(entries[5], color=ACCENT, scale_factor=1.15), run_time=0.45)
        self.wait(2.0)
        op3 = MathTex(r"R_3\to R_3+R_2", font_size=38, color=WHITE).move_to([0, 2.2, 0])
        source3, target3 = outline(rows[1], "#35B9C8"), outline(rows[2], "#9874DC")
        self.play(FadeOut(pivot2), FadeOut(explain2), Write(op3), Create(source3), Create(target3), run_time=0.6)
        calc3 = MathTex(r"[0,1,0\mid2]+[0,-1,1\mid1]", font_size=38, color=WHITE).move_to([0, -2.15, 0])
        result3 = MathTex(r"[0,0,1\mid3]", font_size=40, color=GREEN).move_to(calc3)
        self.play(Write(calc3), run_time=0.8)
        self.wait(3.0)
        self.play(FadeOut(calc3), FadeIn(result3), run_time=0.4)
        self.wait(2.0)
        entries = replace_row(self, entries, 2, ECHELON[2])
        rows[2] = VGroup(*entries[8:12])
        self.play(FadeOut(source3), FadeOut(target3), FadeOut(op3), FadeOut(result3), run_time=0.4)
        self.wait(10.15)  # Hold the updated matrix before presenting echelon form.

        # Final echelon form: identify pivots and zeros below them; no back substitution.
        echelon_label = heading("ROW ECHELON FORM", 2.62, 25)
        self.play(FadeIn(echelon_label, shift=UP * 0.1), run_time=0.5)
        pivot_boxes = VGroup(*(outline(entries[i], ACCENT, 0.08) for i in (0, 5, 10)))
        zero_boxes = VGroup(*(outline(entries[i], GREEN, 0.08) for i in (4, 8, 9)))
        self.play(Create(pivot_boxes), Create(zero_boxes), run_time=0.7)
        self.play(Indicate(pivot_boxes, color=ACCENT, scale_factor=1.05), run_time=0.5)
        self.play(Indicate(zero_boxes, color=GREEN, scale_factor=1.05), run_time=0.5)
        self.wait(9.8)  # Part 5: 12 seconds.

        next_title = Text("NEXT: BACK SUBSTITUTION", font="Avenir Next", font_size=24, weight="BOLD", color=WHITE).move_to([0, -2.7, 0])
        self.play(FadeIn(next_title, shift=UP * 0.1), run_time=0.5)
        self.wait(4.5)  # Part 6: 5 seconds.
        self.play(FadeOut(VGroup(title, echelon_label, next_title, *entries, brackets, divider, pivot_boxes, zero_boxes)), run_time=0.5)

