"""Scene 1: introduce the three-equation system and its unknown variables."""

from manim import (
    WHITE,
    LEFT,
    RIGHT,
    UP,
    Brace,
    Circle,
    Circumscribe,
    Create,
    Dot,
    FadeIn,
    FadeOut,
    Indicate,
    LaggedStart,
    Line,
    MathTex,
    MovingCameraScene,
    ReplacementTransform,
    SurroundingRectangle,
    Text,
    Transform,
    VGroup,
    Write,
    config,
    linear,
    smooth,
)


NAVY = "#071426"
PANEL = "#0A1C32"
MUTED = "#91A9C4"
ACCENT = "#64D9F5"
X_COLOR = "#4388D8"
Y_COLOR = "#35B9C8"
Z_COLOR = "#9874DC"

config.pixel_width = 1920
config.pixel_height = 1080
config.frame_rate = 30
config.background_color = NAVY


EQUATION_TOKENS = (
    ["x", "+", "y", "+", "z", "=", "6"],
    ["2", "x", "+", "y", "+", "3", "z", "=", "13"],
    ["x", "+", "2", "y", "+", "z", "=", "8"],
)
VARIABLE_COLORS = {"x": X_COLOR, "y": Y_COLOR, "z": Z_COLOR}


def make_equation(tokens: list[str], y: float, font_size: int = 48) -> MathTex:
    """Create a colored, equals-aligned equation row."""
    equation = MathTex(*tokens, font_size=font_size)
    equals_index = tokens.index("=")

    for token, part in zip(tokens, equation):
        part.set_color(VARIABLE_COLORS.get(token, WHITE))

    equation[equals_index].move_to([1.0, y, 0])
    left_side = VGroup(*equation[:equals_index]).arrange(RIGHT, buff=0.075)
    right_side = VGroup(*equation[equals_index + 1 :]).arrange(RIGHT, buff=0.075)
    left_side.next_to(equation[equals_index], LEFT, buff=0.32)
    right_side.next_to(equation[equals_index], RIGHT, buff=0.32)
    return equation


def variable_parts(equation: MathTex, tokens: list[str], variable: str) -> VGroup:
    """Return each matching variable glyph from an equation row."""
    return VGroup(*(equation[i] for i, token in enumerate(tokens) if token == variable))


def make_title(text: str = "GAUSSIAN ELIMINATION") -> Text:
    return (
        Text(
            text,
            font_size=52,
            font="Avenir Next",
            weight="BOLD",
            color=WHITE,
        )
        .set_color_by_gradient(WHITE, "#A4EAF5")
    )


class Introduction(MovingCameraScene):
    """A 45-second, voiceover-paced opening for the Gaussian Elimination lesson."""

    def construct(self) -> None:
        self.camera.background_color = NAVY

        # Sparse, low-contrast math marks stay near the edges of the composition.
        ambient = VGroup()
        marks = [
            (r"x+y", [-5.35, 2.45, 0], X_COLOR, 0.12),
            (r"\sum", [5.35, 2.35, 0], ACCENT, 0.13),
            (r"Ax=b", [-5.45, -1.75, 0], ACCENT, 0.12),
            (r"\int", [5.45, -2.0, 0], Z_COLOR, 0.13),
            (r"+", [-4.6, 0.35, 0], Y_COLOR, 0.10),
            (r"=", [4.6, 0.65, 0], ACCENT, 0.10),
        ]
        for tex, point, color, opacity in marks:
            mark = MathTex(tex, font_size=31, color=color).move_to(point)
            mark.set_opacity(opacity)
            ambient.add(mark)
        for x, y in ((-5.9, 1.1), (-5.1, -2.9), (5.9, 1.25), (5.1, -3.0)):
            mote = Dot([x, y, 0], radius=0.018, color=ACCENT)
            mote.set_opacity(0.22)
            ambient.add(mote)

        # Opening title card: begin on navy, reveal the subtle math field, then zoom in.
        title = make_title().move_to([0, 1.08, 0])
        title_rule = Line(LEFT * 1.05, RIGHT * 1.05)
        title_rule.set_stroke(ACCENT, width=2.5, opacity=0.72)
        title_rule.move_to([0, 0.48, 0])
        subtitle = Text(
            "Solving Systems of Linear Equations",
            font_size=28,
            font="Avenir Next",
            color=WHITE,
        ).move_to([0, -0.22, 0])

        self.play(FadeIn(ambient), run_time=0.6)
        self.play(
            Write(title),
            Create(title_rule),
            self.camera.frame.animate.scale(0.985),
            run_time=2.05,
            rate_func=smooth,
        )
        self.play(FadeIn(subtitle, shift=UP * 0.1), run_time=0.7)
        self.wait(1.65)

        # At five seconds, the title recedes into a small running header.
        problem_heading = Text(
            "THE PROBLEM",
            font_size=20,
            font="Avenir Next",
            weight="BOLD",
            color=ACCENT,
        ).move_to([0, 2.35, 0])
        self.play(
            title.animate.scale(0.46).move_to([0, 3.33, 0]).set_opacity(0.2),
            FadeOut(subtitle),
            FadeOut(title_rule),
            run_time=0.95,
            rate_func=smooth,
        )
        self.play(FadeIn(problem_heading), run_time=0.4)

        unknowns = VGroup()
        unknown_chips = VGroup()
        for variable, color, x in (("x", X_COLOR, -2.0), ("y", Y_COLOR, 0.0), ("z", Z_COLOR, 2.0)):
            halo = Circle(radius=0.57, color=color, stroke_width=1.6)
            halo.set_fill(color=color, opacity=0.06).move_to([x, 0.15, 0])
            glyph = MathTex(variable, font_size=58, color=color).move_to([x, 0.15, 0])
            unknowns.add(halo)
            unknown_chips.add(glyph)
        unknown_caption = Text(
            "THE SAME THREE UNKNOWN VARIABLES",
            font_size=17,
            font="Avenir Next",
            weight="BOLD",
            color=MUTED,
        ).move_to([0, -1.05, 0])
        self.play(
            Create(unknowns),
            lagged_fade_in(unknown_chips),
            FadeIn(unknown_caption),
            run_time=0.9,
        )
        self.play(ambient.animate.shift(UP * 0.12), run_time=2.15, rate_func=linear)
        self.play(FadeOut(ambient), run_time=0.6)

        # First equation: replace the section heading, then write the equation left to right.
        equation_heading = Text(
            "EQUATION 01",
            font_size=20,
            font="Avenir Next",
            weight="BOLD",
            color=ACCENT,
        ).move_to(problem_heading)
        self.play(
            ReplacementTransform(problem_heading, equation_heading),
            FadeOut(unknowns),
            FadeOut(unknown_chips),
            FadeOut(unknown_caption),
            run_time=0.7,
        )

        first_eq = make_equation(EQUATION_TOKENS[0], y=0.0, font_size=58)
        self.play(Write(first_eq), run_time=1.8)
        for variable in ("x", "y", "z"):
            part = variable_parts(first_eq, EQUATION_TOKENS[0], variable)
            self.play(Indicate(part, color=VARIABLE_COLORS[variable], scale_factor=1.12), run_time=0.45)
        self.wait(3.15)

        # Second equation: lift the first row, write the next, and call attention to 2 and 3.
        second_heading = Text(
            "EQUATION 02",
            font_size=20,
            font="Avenir Next",
            weight="BOLD",
            color=ACCENT,
        ).move_to(equation_heading)
        first_compact = make_equation(EQUATION_TOKENS[0], y=0.8, font_size=44)
        second_eq = make_equation(EQUATION_TOKENS[1], y=-0.2, font_size=44)
        self.play(
            ReplacementTransform(equation_heading, second_heading),
            Transform(first_eq, first_compact),
            Write(second_eq),
            run_time=1.5,
            rate_func=smooth,
        )
        self.play(Indicate(second_eq[0], color=ACCENT, scale_factor=1.2), run_time=0.5)
        self.play(Indicate(second_eq[5], color=ACCENT, scale_factor=1.2), run_time=0.5)
        self.wait(4.5)

        # Third equation: make room, then complete the three-row system.
        third_heading = Text(
            "EQUATION 03",
            font_size=20,
            font="Avenir Next",
            weight="BOLD",
            color=ACCENT,
        ).move_to(second_heading)
        first_final = make_equation(EQUATION_TOKENS[0], y=0.95, font_size=44)
        second_final = make_equation(EQUATION_TOKENS[1], y=0.0, font_size=44)
        third_eq = make_equation(EQUATION_TOKENS[2], y=-0.95, font_size=44)
        self.play(
            ReplacementTransform(second_heading, third_heading),
            Transform(first_eq, first_final),
            Transform(second_eq, second_final),
            Write(third_eq),
            run_time=1.5,
            rate_func=smooth,
        )
        for variable in ("x", "y", "z"):
            parts = VGroup(
                variable_parts(first_eq, EQUATION_TOKENS[0], variable),
                variable_parts(second_eq, EQUATION_TOKENS[1], variable),
                variable_parts(third_eq, EQUATION_TOKENS[2], variable),
            )
            self.play(Indicate(parts, color=VARIABLE_COLORS[variable], scale_factor=1.06), run_time=0.4)
        self.wait(3.3)

        # Frame the complete system and highlight matching variables across all rows.
        rows = VGroup(first_eq, second_eq, third_eq)
        system_frame = SurroundingRectangle(
            rows,
            color="#315A7A",
            buff=0.42,
            corner_radius=0.16,
            stroke_width=1.6,
        )
        system_brace = Brace(rows, LEFT, buff=0.2, color=ACCENT)
        self.play(Create(system_frame), Create(system_brace), run_time=1.1)
        for variable in ("x", "y", "z"):
            parts = VGroup(
                variable_parts(first_eq, EQUATION_TOKENS[0], variable),
                variable_parts(second_eq, EQUATION_TOKENS[1], variable),
                variable_parts(third_eq, EQUATION_TOKENS[2], variable),
            )
            self.play(Indicate(parts, color=VARIABLE_COLORS[variable], scale_factor=1.1), run_time=0.65)
            self.wait(0.2)
        self.wait(4.35)

        # Final beat: the title returns, while the system dims and the question takes focus.
        final_title = make_title().move_to([0, 2.45, 0])
        final_question = MathTex(
            r"\text{How do we find }",
            "x",
            r"\text{, }",
            "y",
            r"\text{ and }",
            "z",
            r"\text{?}",
            font_size=38,
        ).move_to([0, -2.45, 0])
        final_question.set_color(WHITE)
        final_question.set_color_by_tex("x", X_COLOR)
        final_question.set_color_by_tex("y", Y_COLOR)
        final_question.set_color_by_tex("z", Z_COLOR)
        question_frame = SurroundingRectangle(
            final_question,
            color="#315A7A",
            buff=0.35,
            corner_radius=0.16,
            stroke_width=1.3,
        )
        self.play(
            Transform(title, final_title),
            FadeOut(third_heading),
            rows.animate.set_opacity(0.24),
            system_frame.animate.set_stroke(opacity=0.18),
            system_brace.animate.set_opacity(0.18),
            run_time=0.9,
            rate_func=smooth,
        )
        self.play(Circumscribe(title, color=ACCENT, time_width=0.75, fade_out=True), run_time=1.1)
        self.play(FadeIn(question_frame), Write(final_question), run_time=1.3)
        self.wait(2.4)

        self.play(
            *(FadeOut(mob, shift=UP * 0.06) for mob in list(self.mobjects)),
            run_time=1.3,
        )


def lagged_fade_in(mobjects: VGroup):
    """Fade a short row of variable glyphs in sequence without extra effects."""
    return LaggedStart(*(FadeIn(mob, shift=UP * 0.08) for mob in mobjects), lag_ratio=0.18)

