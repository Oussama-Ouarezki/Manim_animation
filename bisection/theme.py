from manim import *

class RoyalMathThemes(Scene):
    def construct(self):
        # Define theme color sets
        themes = [
            {
                "name": "Dark Theme",
                "background": "#0f0f1a",   # deep purple-black
                "text": "#ffffff",         # white
                "purple": "#9f7aea",
                "blue": "#4fd1c5"
            },
            
             {
                "name": "Regal Plum",
                "background": "#3e2723",  # Dark brown
                "text": "#fce4ec",        # Pinkish white
                "purple": "#ab47bc",     # Medium purple
                "blue": "#ffd54f"    # Gold accent
            },
        ]

        for theme in themes:
            # Set background color
            self.camera.background_color = theme["background"]

            # Title text with purple
            title = Text(theme["name"], color=theme["purple"], font_size=60)
            title.to_edge(UP)

            # Math expression with blue accents
            formula = MathTex(r"P(A|B) = \frac{P(B|A)P(A)}{P(B)}", font_size=48, color=theme["text"])
            formula.set_color_by_tex("P(A)", theme["blue"])
            formula.set_color_by_tex("P(B)", theme["blue"])
            formula.set_color_by_tex("P(B|A)", theme["purple"])
            formula.next_to(title, DOWN)

            # Graph of a simple function (sin(x))
            axes = Axes(
                x_range=[-3, 3],
                y_range=[-1.5, 1.5],
                axis_config={"color": theme["text"]}
            )
            graph = axes.plot(lambda x: np.sin(x), color=theme["blue"])
            graph_label = axes.get_graph_label(graph, label="\\sin(x)", color=theme["purple"])
            graph_group = VGroup(axes, graph, graph_label)
            graph_group.scale(0.8)
            graph_group.next_to(formula, DOWN, buff=0.7)

            # Animate everything
            self.play(FadeIn(title), FadeIn(formula), FadeIn(graph_group))
            self.wait(2)

            # Clear before next theme
            self.play(FadeOut(title), FadeOut(formula), FadeOut(graph_group))