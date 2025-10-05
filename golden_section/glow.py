from manim import *
class Glow(VGroup):
    """A reusable glow effect that can be added to objects."""
    
    def __init__(
        self,
        layer_colors=["#3399FF", "#66B2FF"],
        layer_radius=4,
        layer_num=80,
        **kwargs
    ):
        super().__init__(**kwargs)
        self.layer_colors = layer_colors
        self.layer_radius = layer_radius
        self.layer_num = layer_num
        self.create_glow()
    
    def create_glow(self):
        """Create the glow effect using multiple concentric arcs."""
        color_list = color_gradient(self.layer_colors, self.layer_num)
        opacity_func = lambda t: 1500 * (1 - abs(t - 0.009) ** 0.0001)
        rate_func = lambda t: t**2
        
        for i in range(self.layer_num):
            self.add(
                Arc(
                    radius=self.layer_radius * rate_func((0.5 + i) / self.layer_num),
                    angle=TAU,
                    color=color_list[i],
                    stroke_width=101 * (rate_func((i + 1) / self.layer_num) - rate_func(i / self.layer_num)) * self.layer_radius,
                    stroke_opacity=opacity_func(rate_func(i / self.layer_num)),
                ))
    
    def set_glow(self, layer_colors=None, layer_radius=None):
        """Update glow parameters."""
        if layer_colors is not None:
            self.layer_colors = layer_colors
        if layer_radius is not None:
            self.layer_radius = layer_radius
        self.clear()  # Remove old glow
        self.create_glow()  # Create new glow with updated parameters


class MyScene(Scene):
    def construct(self):
        c1=Circle
        # Add glow to an object
        glow = Glow(layer_colors=["#FF0000", "#FF9999"], layer_radius=6)
        c1.add(glow)

        # Later update the glow if needed
        glow.set_glow(layer_colors=["#00FF00", "#99FF99"], layer_radius=8)
        self.wait(2)