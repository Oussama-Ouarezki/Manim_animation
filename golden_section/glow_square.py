from manim import *

class SmoothSquareGlow(Scene):
    def construct(self):
        def create_glow(vmobject, col=YELLOW):
            glow_group = VGroup()
            for idx in range(60):  # Reduced layers for performance
                opacity = 0.01 * (1 - (idx/60)**2)
                size=(vmobject.get_width()+vmobject.get_height())/2  # Smoother falloff
                new_circle = Circle(
                    radius=size * (1 + idx/15),  # More gradual size increase
                    stroke_opacity=0,  # No stroke
                    fill_color=col,
                    fill_opacity=opacity
                ).move_to(vmobject)
                glow_group.add(new_circle)
            return glow_group 
        
        # Create square with glow
        square = Rectangle(height=1,width=1).set_fill(DARK_BROWN, opacity=1)
        glow = create_glow(square, col=LIGHT_BROWN).set_z_index(-1)  # Slightly larger than square
        
        group = VGroup(square, glow)
        
        # Animation
        self.add(group)
        self.play(group.animate.shift(LEFT*2))
        self.play(group.animate.shift(RIGHT*4))
        self.wait(1)