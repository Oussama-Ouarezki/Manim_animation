from manim import *

class RealisticGlowScene(Scene):
    def construct(self):
        # Base square
        black_square = Square(side_length=1.9,fill_color=BLACK, fill_opacity=1, stroke_width=0).set_z_index(3)

        base_square = Square(color=WHITE, stroke_width=2)
        self.add(base_square,black_square)
        
        # Number of glow layers
        layers = 40
        opacity_func = lambda t: 1500 * (1 - abs(t - 0.009) ** 0.0001)
        rate_func = lambda t: t**2
        # Create glow effect with exponential falloff
        for i in range(1, layers + 1):
            # Exponential falloff for width and opacity
            #width = 3 * (1.2 ** i)
            #opacity = 0.8 * (0.85 ** i)

            
            # Color shifts from white to yellow to orange
            if i < layers/3:
                color = interpolate_color(WHITE, YELLOW, i/(layers/3))
            else:
                color = interpolate_color(YELLOW, ORANGE, (i-layers/3)/(2*layers/3))
            
            glow_layer = Square(
                stroke_width=101 * (rate_func((i + 1) / layers) - rate_func(i / layers)) *glow_layer.width,
                stroke_opacity=opacity_func(rate_func(i / layers)),
                color=color
            )
            self.add(glow_layer)
            
        # Add a bright core for extra realism
        core_glow = Square(
            stroke_width=10,
            stroke_opacity=0.3,
            fill_opacity=0.1,
            fill_color=YELLOW,
            color=YELLOW
        )
        self.add(core_glow)