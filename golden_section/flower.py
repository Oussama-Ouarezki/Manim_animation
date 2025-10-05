from manim import *
class GlowEffect:
    def __init__(self, mobject, layer_colors=["#3399FF", "#66B2FF"], layer_radius=4, layer_num=80):
        self.mobject = mobject
        self.layer_colors = layer_colors
        self.layer_radius = layer_radius
        self.layer_num = layer_num
        
    def create_glow(self):
        color_list = color_gradient(self.layer_colors, self.layer_num)
        opacity_func = lambda t: 1500 * (1 - abs(t - 0.009) ** 0.0001)
        rate_func = lambda t: t**2
        
        glow_layers = VGroup()
        
        # Determine base size based on mobject type
        if isinstance(self.mobject, Circle):
            base_size = self.mobject.radius
            create_shape = lambda r: Circle(radius=r)
        elif isinstance(self.mobject, Triangle):
            # For Triangle, use height as base size
            base_size = self.mobject.height/2
            create_shape = lambda r: Triangle().scale(r/base_size if base_size > 0 else 1)
        elif isinstance(self.mobject, Square):
            base_size = self.mobject.side_length/2
            create_shape = lambda r: Square(side_length=r*2)
        else:
            raise ValueError("Unsupported mobject type. Only Circle, Square, and Triangle are supported.")
        
        for i in range(self.layer_num):
            size = base_size + self.layer_radius * rate_func((0.5 + i) / self.layer_num)
            glow_layer = create_shape(size)
            glow_layer.set_style(
                stroke_color=color_list[i],
                stroke_width=101 * (rate_func((i + 1) / self.layer_num) - rate_func(i / self.layer_num)) * self.layer_radius,
                stroke_opacity=opacity_func(rate_func(i / self.layer_num)),
                fill_opacity=0
            )
            glow_layers.add(glow_layer)
        
        return glow_layers


class Flower(Scene):
    def construct(self):
        # Create petals using ParametricFunction
        petals = VGroup()
        for i in range(8):  # 8 petals
            petal = ParametricFunction(
                lambda t: np.array([
                    np.sin(2 * t) * np.cos(t + i * PI / 4),
                    np.sin(2 * t) * np.sin(t + i * PI / 4),
                    0
                ]),
                t_range=[0, PI],
                color=PINK
            ).set_style(fill_color=PINK,fill_opacity=1,sheen_direction=UR,sheen_factor=0.3)
            petals.add(petal)
        petal.set_z_index(2)
        # Draw the petals one by one
        self.play(Create(petals), run_time=3)

        # Add a yellow circle as the center
        center = Circle(radius=0.3, color=YELLOW, fill_opacity=1).set_style(sheen_direction=UR,sheen_factor=0.3).set_z_index(3)
        self.play(Create(center), run_time=1)

        c=Circle(radius=1).set_style(fill_color=YELLOW,fill_opacity=1,stroke_opacity=0,sheen_factor=0.3,sheen_direction=DL)
        cglow=GlowEffect(c,[YELLOW]).create_glow()
        gg=VGroup(c,cglow)
        gg.shift(UP*4+RIGHT*6.6)
        self.play(Create(gg))

        line=Line(ORIGIN,[0,-7,0]).set_style(stroke_width=5)
        self.play(Write(line))
        r=Rectangle(height=6,width=20,color=BLUE_C).set_style(fill_color=BLUE_C,fill_opacity=1).shift(UP*1).set_z_index(-1)

        self.play(Create(r))
        rc=r.copy()
        rc.set_style(fill_color=GREEN_C,sheen_direction=UR,sheen_factor=0.3).shift(ORIGIN).shift(DOWN*6)
        self.play(Create(rc))
        self.wait(2)
        arabic_text = Text("مرحبا يا ماما", font="Amiri", font_size=57).shift(UP*2)
        self.play(Write(arabic_text))

if __name__ == "__main__":
    from manim import config
    config.renderer = "opengl"  # or "cairo" if you prefer
    scene = Flower()
    scene.render()
    