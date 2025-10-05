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

class LogoGlow(Scene):
    def construct(self):
        
        #self.camera.background_color = "#E6E6E6"
        
        #self.next_section(skip_animations=True)
        
        stochastic_ways = VGroup(
            Text("Stochastic",font="Comfortaa",),
            Text(" Ways",font="Comfortaa",),
            
            ).set_color(color="#E6E6E6").move_to(ORIGIN).shift(UP*0.25).set_z_index(4)
        
        colors = ["#00d2ff", "#3a7bd5", "#6a3093", "#6a3093", "#b06ab3"]  # Hex codes for vibrancy
        
        stochastic_ways.set_color(WHITE)

        circle=Circle(radius=2).set_color_by_gradient(color_gradient([PURPLE,BLUE], 2)).set_z_index(3)
        
        #circle.set_opacity([0.2,0.7])

        
        self.play(Create(circle))
        self.play(circle.animate.set_opacity([1,1]))
        
        #
        
        self.play(Write(stochastic_ways[0]),Write(stochastic_ways[1].next_to(stochastic_ways[0],DOWN)))


        circle_glow = GlowEffect(circle,).create_glow()
        c=VGroup(circle_glow,circle)
        self.add(circle_glow)
        
class Logo(Scene):
    def construct(self):
        
        #self.camera.background_color = "#E6E6E6"
        
        #self.next_section(skip_animations=True)
        
        stochastic_ways = VGroup(
            Text("Stochastic",font="Comfortaa",),
            Text(" Ways",font="Comfortaa",),
            
            ).set_color(color="#E6E6E6").move_to(ORIGIN).shift(UP*0.25).set_z_index(4)
        
        colors = ["#00d2ff", "#3a7bd5", "#6a3093", "#6a3093", "#b06ab3"]  # Hex codes for vibrancy
        
        stochastic_ways.set_color(WHITE)

        circle=Circle(radius=2).set_color_by_gradient(color_gradient([PURPLE,BLUE], 2)).set_z_index(3)
        
        #circle.set_opacity([0.2,0.7])
        
        
        self.play(Create(circle))
        

        self.play(circle.animate.set_opacity([1,1]))
        
        #
        
        self.play(Write(stochastic_ways[0]),Write(stochastic_ways[1].next_to(stochastic_ways[0],DOWN)))
        
        self.next_section()
        circles=VGroup(

            Circle(radius=2 ).set_fill(color=PURPLE, opacity=0.6).set_stroke(opacity=0).set_z_index(1),
            Circle(radius=2).set_fill(color=PURPLE_C, opacity=0.7).set_stroke(opacity=0).set_z_index(2)

        )
        
        self.add(circle,circles)
        
        for i in range(0,2):
            if i%2==0:
                size=1.6
                self.add(circle,circles[0],circles[1])
                self.play(AnimationGroup(
                    circles[0].animate.scale(size).set_rate_functions(smooth),
                    circles[1].animate.scale(size).set_rate_functions(lambda t: t**3),
                    lag_ratio=0.2,  # Makes them run at the same time
                    run_time=2 # Total run_time (longest one applies)
                ))
            else:
                self.add(circle,circles[0],circles[1])
                self.play(AnimationGroup(
                    circles[1].animate.scale(1/size).set_rate_functions(smooth),
                    circles[0].animate.scale(1/size).set_rate_functions(lambda t: t**3),
                    lag_ratio=0.2,  # Makes them run at the same time
                    run_time=2 # Total run_time (longest one applies)
                ))
        self.remove(circles[0],circles[1])
        self.play(Uncreate(circle),Unwrite(stochastic_ways))
        
        
