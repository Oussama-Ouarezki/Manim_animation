from manim import *

class GlowEffectExample(Scene):  # Changed class name to match what we'll run
    def construct(self):
        # Create a text object
        text = Text("GLOW", font_size=96, color=YELLOW)
        
        # Option 1: Simple glow using SurroundingRectangle (works best with shapes)
        circle = Circle(radius=1.5, color=BLUE, fill_opacity=1)
        circle_glow = SurroundingRectangle(
            circle,
            color=BLUE,
            buff=0.5,
            fill_opacity=0.2,
            stroke_width=0,
            blur_radius=30
        )
        
        # Option 2: Better text glow using multiple layers
        text_glow = VGroup()
        for intensity in [20, 40, 60]:
            text_glow.add(
                text.copy()
                .set_stroke(width=intensity/3)
                .set_fill(opacity=0.5/(intensity/20))
            )
        
        # Animate the glow
        self.add(circle_glow, circle)
        self.wait(0.5)
        self.play(FadeIn(text_glow, text))
        self.wait()
        
        # Pulsing animation
        for _ in range(2):
            self.play(
                circle.animate.scale(1.2),
                circle_glow.animate.scale(1.2).set_opacity(0.4),
                rate_func=there_and_back,
                run_time=2
            )
        self.wait()