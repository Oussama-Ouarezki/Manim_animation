from manim import *

class Glow(Scene):
    def construct(self):
        def create_glow(vmobject, rad=1, col=YELLOW):
            glow_group = VGroup()
            for idx in range(100):
                new_circle = Circle(
                    radius=rad * (1 + idx/20),  # More gradual radius increase
                    stroke_opacity=0, 
                    fill_color=col,
                    fill_opacity=0.01 * (1 - idx/100)  # More gradual opacity decrease
                ).move_to(vmobject)
                glow_group.add(new_circle)
            return glow_group 
        
        c = Circle(radius=1).set_fill(DARK_BROWN, opacity=1)
        self.add(c)
        c2 = create_glow(c, rad=1,col=LIGHT_BROWN)  # Using same base radius as the circle
        self.add(c2)

        cir=VGroup(c,c2)
        
        self.play(cir.animate.shift(LEFT*2))
        self.play(cir.animate.shift(RIGHT*4  ))
        
        self.wait(2)