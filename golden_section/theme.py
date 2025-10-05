from manim import *

# Set global defaults (applies to all scenes)
config.background_color = "#0f0f1a"  # Dark purple-black background

# Default text color for all text/math
Text.set_default(color="#4fd1c5")     # White text
MathTex.set_default(color="#9f7aea")  # White math
DecimalNumber.set_default(color="#9f7aea")  # For numbers

# Default graph/axes colors
ParametricFunction.set_default(color="#9f7aea")     # Blue curves
from manim import *
from manim import *




class MyScene(Scene):
    def construct(self):
        a=Axes()
        graph=a.plot(lambda x:x**2*0.2)
        t=Text('x square').to_corner(UL)
        l=[a,graph,t]
        for s in l:
            self.play(Write(s))
        self.wait(2)