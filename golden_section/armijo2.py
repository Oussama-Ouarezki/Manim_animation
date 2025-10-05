from manim import *
import numpy as np
from scipy.optimize import brentq

class VisualizeRoot(Scene):
    def construct(self):
        # Create axes
        axes = Axes(
            x_range=[-2, 3, 1],
            y_range=[-4, 4, 1],
            x_length=8,
            y_length=5,
            axis_config={"include_numbers": True},
        ).to_edge(DOWN)

        self.play(Create(axes))

        # Define function
        def func(x):
            return x**3 - x - 2

        # Find root using brentq
        root = brentq(func, 1, 2)

        # Plot function
        graph = axes.plot(func, color=BLUE)
        graph_label = axes.get_graph_label(graph, label="f(x)")

        self.play(Create(graph), Write(graph_label))

        # Plot the root as a dot
        root_dot = Dot(point=axes.c2p(root, 0), color=RED)
        root_label = MathTex(f"x \\approx {root:.2f}").next_to(root_dot, UP)

        self.play(FadeIn(root_dot), Write(root_label))
        self.wait()
