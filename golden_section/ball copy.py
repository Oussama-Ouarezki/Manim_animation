from manim import *
import numpy as np

class CircleGlow(VGroup):
    def __init__(
        self,
        position: np.ndarray = ORIGIN,  # Position of the circle
        circle_color: str = BLUE,  # Color of the inner circle
        glow_colors: list = ["#3399FF", "#66B2FF"],  # Gradient colors for glow
        circle_radius: float = 0.3,  # Radius of inner circle
        glow_radius: float = 2,  # Size of glow effect
        add_glow: bool = True,  # Whether to add glow effect
        **kwargs,
    ) -> None:
        """A circle with customizable glow effect.
        
        Parameters
        ----------
        position
            The position of the circle.
        circle_color
            Color of the central circle.
        glow_colors
            List of colors for the glow gradient.
        circle_radius
            Radius of the central circle.
        glow_radius
            Maximum radius of the glow effect.
        add_glow
            Whether to add a glowing effect.
        kwargs
            Additional parameters to be passed to ``VGroup``.
        """
        VGroup.__init__(self, **kwargs)
        
        self.position = position
        self.radius = circle_radius

        # Add glowing effect if enabled
        if add_glow:
            layer_num = 80  # Number of glow layers
            color_list = color_gradient(glow_colors, layer_num)  # Create color gradient
            # Function to calculate opacity for each layer
            opacity_func = lambda t: 1500 * (1 - abs(t - 0.009) ** 0.0001)
            # Function to determine radius progression
            rate_func = lambda t: t**2

            # Create multiple concentric arcs for the glow effect
            for i in range(layer_num):
                self.add(
                    Arc(
                        radius=glow_radius * rate_func((0.5 + i) / layer_num),
                        angle=TAU,
                        color=color_list[i],
                        stroke_width=101 * (rate_func((i + 1) / layer_num) - rate_func(i / layer_num)) * glow_radius,
                        stroke_opacity=opacity_func(rate_func(i / layer_num)),
                    ).shift(position)
                )

        # Add the central circle with specified color and radius
        self.add(Circle(radius=circle_radius, color=circle_color, fill_opacity=1).move_to(position))
        
        # Ensure all elements are rendered above other objects
        for mob in self:
            mob.set_z_index(1)


class CircleGlowExample(Scene):
    def construct(self):
        # Example with custom parameters
        circle1 = CircleGlow(
            position=LEFT * 2,
            circle_color=RED,
            glow_colors=["#FF3333", "#FF6666"],  # Red gradient
            circle_radius=0.2,
            glow_radius=5
        )
        
        circle2 = CircleGlow(
            position=RIGHT * 2,
            circle_color=GREEN,
            glow_colors=["#33FF33", "#66FF66"],  # Green gradient
            circle_radius=0.3,
            glow_radius=1.5
        )
        
        self.add(circle1, circle2)
        self.wait()