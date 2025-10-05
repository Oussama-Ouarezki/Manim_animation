from manim import *

class CircleToppedMobject(VMobject):
    def add_circle_on_top(self, radius=0.5, color=WHITE, offset=0.1):
        top = self.get_top()
        circle = Circle(radius=radius, color=color)
        circle.move_to(top + offset * UP)
        return circle

class CircleToppedSquare(Square, CircleToppedMobject):
    pass

class CircleOnTopExample(Scene):
    def construct(self):
        # Create our custom square that has the circle method
        square = CircleToppedSquare()
        self.play(Create(square))
        
        # Now we can call the method
        top_circle = square.add_circle_on_top(radius=0.3, color=RED)
        self.play(Create(top_circle))