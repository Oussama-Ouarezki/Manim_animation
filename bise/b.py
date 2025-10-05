from manim import *
import nump as np
#config.background_color = "#0f0f1a" # Dark purple-black background

#ParametricFunction.set_default(color="#4fd1c5") 
#Axes.set_default(axis_config={"color": "#9f7aea"}) # Purple axes

#config.background_color = "#1b0b2e" # Dark purple-black background



class Introo(MovingCameraScene):
    def construct(self):

        
        exact_line_search=Text("Exact Line Search Methodes",font_size=43).set_color_by_gradient(color_gradient([PURPLE,BLUE],2))
        bisection_title=Text("Bisection",font_size=43)
        golden_section=Text("Golden Section",font_size=43)

        self.play(Write(exact_line_search))
        
        self.wait(0.5)
        self.play(exact_line_search.animate.to_edge(UP))
        
        self.wait(0.5)
        self.play(Write(bisection_title))
        
        self.wait(0.5)
        self.play(bisection_title.animate.to_edge(LEFT,buff=1))
        self.wait(0.5)
        self.play(Write(golden_section))
        self.wait(0.5)

        self.play(golden_section.animate.to_edge(RIGHT,buff=0.7))


        colors = [
    
    
    "#4fd1c5",  # Soft green
    
]

        unimodal_text = Text("Unimodal",font_size=43).set_color_by_gradient(color_gradient(["#c884ff",'#9f7aea',"#6b2296"],3)).shift(DOWN * 2)

        self.wait(0.5)
        self.play(Write(unimodal_text),)
        self.wait(0.5)
        self.play(Wiggle(unimodal_text),run_time=1.7)
        self.wait(0.5)
        
        self.play(
            AnimationGroup(
                self.camera.frame.animate.move_to([0, -5.5, 0]),
                #bisection_title.animate.set_color_by_gradient(PURPLE, BLUE),
                Unwrite(bisection_title),
                Unwrite(golden_section),
                run_time=2
            )
        )
        
        self.wait(0.5)
                
        question=Text('Now, what does "unimodal" mean?',font_size=37).shift(DOWN*5.5)

        self.play(Write(question))
        self.wait(0.5)
        self.play(ApplyWave(question))
        self.wait(0.5)
        self.play(FadeOut(question,shift=DOWN*0.5),run_time=1)
        
        self.wait(0.5)
               


class Unimodal(Scene):
    def construct(self):
        unimodal_text = Text("Unimodal",font_size=43).set_color_by_gradient(color_gradient(["#c884ff",'#9f7aea',"#6b2296"],3)).to_edge(UP,buff=0.17 )
        self.add(unimodal_text)
        x_square= MathTex(r"f(x)=x^2").scale(0.7).to_corner(UL)

        self.play(Write(x_square))
        self.wait(1)

        AB=MathTex(r"[a,b]=[-1,1]").next_to(x_square,DOWN,buff=0.4).scale(0.7)

        self.play(Write(AB))

        
        axes=Axes(
            x_range=[-3,3,1],
            y_range=[-1,4,1]
        )

        self.play(Write(axes))

        def func(x):
            return x**2+1

        graph_x2=axes.plot(func,)

        self.play(Create(graph_x2))
        self.wait(1)

        derivative = VGroup(
            MathTex(r"f'(x) \leq 0"),  # Fixed LaTeX syntax
            MathTex(r"f'(x) > 0")
            ).scale(0.7).arrange(DOWN).to_edge(LEFT)
        
        
        self.play(Write(derivative))

        x_a=-1
        y_a=func(x_a)

        x_a_c2p = axes.c2p(x_a, 0)  # a X axis 
        y_a_c2p = axes.c2p(x_a, y_a)  # a Y axis


        x_b=1
        y_b=func(x_b)

        x_b_c2p = axes.c2p(x_b, 0)  # b X axis 
        y_b_c2p = axes.c2p(x_b, y_b)  # b Y axis

        projection_a=Line(x_a_c2p,y_a_c2p,color=RED)
        projection_b=Line(x_b_c2p,y_b_c2p,color=BLUE)


        self.play(Create(projection_a),Create(projection_b))
        self.wait(1)
        #creating dot
        path_a=axes.plot(func,x_range=[-1,0],color=WHITE)
        dot_a=CircleGlow(circle_color=RED,glow_colors=[ "#FF6666","#FF3333"],circle_radius=0.05,glow_radius=2)
        

        self.play(MoveAlongPath(dot_a,path_a,run_time=4),Indicate(derivative[0],run_time=4,color=RED))

        
        path_b=axes.plot(func,x_range=[0,1],color=WHITE)
        dot_b=CircleGlow(circle_color=BLUE,glow_colors=[ "#66FFFF","#3385FF"],circle_radius=0.05,glow_radius=2).move_to(dot_a)
        self.play(ReplacementTransform(dot_a,dot_b))

        self.play(MoveAlongPath(dot_b,path_b,run_time=4),Indicate(derivative[1],run_time=4,color=BLUE))

        self.wait(1)
        
        
        self.play(*[FadeOut(obj,shift=DOWN) for obj in self.mobjects if obj!=unimodal_text])
        simple_explnation = MathTex(r'\text{Unimodal} \rightarrow \text{ means the function has a unique minimum within a given interval}',font_size=35)

        self.wait(1)       
        self.play(Write(simple_explnation))
        self.wait(1)
        self.play(AnimationGroup(
            Unwrite(simple_explnation),
            Unwrite(unimodal_text),
            lag_ratio=0.25
        ))
        
        
                
        




        





class Bisection(MovingCameraScene):
    def construct(self):
        # Set up axes and graph
        axes = Axes(
            x_range=[1, 6, 1],
            y_range=[0, 5, 1],x_length=7  # Half of default width
            
        ).to_edge(RIGHT)
        
        bisection = Text("Bisection",font_size=43).set_color_by_gradient(color_gradient(["#c884ff",'#9f7aea',"#6b2296"],3))
        self.play(Write(bisection))
        self.wait(0.5)
        self.play(bisection.animate.to_edge(UP,buff=0.17 ))
       
        self.play(Write(axes))
        
        def func(x):
            return (x-4)**2 + 1
        graph = axes.plot(func,x_range=[2,6])
        self.play(Create(graph))
        above_pseudo=VGroup(
            Text("[a,b]:the intervalle where the minium exits", font="Monospace"),
            Text("ε:how far we move left and right", font="Monospace"),
            Text("l:The precesion we want ", font="Monospace"),).arrange(DOWN, aligned_edge=LEFT).scale(0.4)

        pseudocode = VGroup(
            Text("WHILE (b - a) ≥ l:", font="Monospace"),
            Text("\t    λ = (a + b)/2 - ε", font="Monospace"),
            Text("\t    μ = (a + b)/2 + ε", font="Monospace"),
            Text("\t    IF φ(λ) > φ(μ):", font="Monospace"),
            Text("\t\t        a = λ", font="Monospace"),
            Text("\t    \t    IF φ(λ) < φ(μ):", font="Monospace"),
            Text(" \t\t       b = μ", font="Monospace"),
            Text("RETURN [a, b]", font="Monospace")
        ).arrange(DOWN, aligned_edge=LEFT).scale(0.4).to_edge(LEFT, buff=0.5)
        
        # Animate line by line
        self.play(Write(pseudocode))
        
        # Initial points
        x_a, x_b = 2, 5
        epsilon = 1
        iterations =4 # ! Number of iterations to show
        
        # Create initial projections and labels
        def create_projection(x, label, col=WHITE):
            y = func(x)
            start = axes.coords_to_point(x, 0)
            end = axes.coords_to_point(x, y)
            line = Line(start, end, color=col)
            dot = Dot(end, color=col)  # Changed color to match line
            text = Text(label, font_size=25, color=col).next_to(start, DOWN)  # Changed text color to match
            return line, dot, text, x, y
        
        self.camera.frame.save_state()
        
        above_pseudo.scale(0.8)
        above_pseudo.next_to(pseudocode,UP,buff=1).shift(RIGHT*1.3)
        self.play(AnimationGroup(
            
            self.camera.frame.animate.move_to(above_pseudo).set(width=above_pseudo.width*1.2),
            Write(above_pseudo),
            lag_ratio=0.2
            ))
        self.wait(1)

        self.play(AnimationGroup(
            Unwrite(above_pseudo),  
            Restore(self.camera.frame),
            lag_ratio=0.3))
        self.wait(1)
    
        proj_a, dot_a, text_a, _, _ = create_projection(x_a, "a",col="#c2e7ff")
        proj_b, dot_b, text_b, _, _ = create_projection(x_b, "b",col="#ffb0b0")
        self.play(
            Write(proj_a),
            Write(proj_b),
            Write(dot_a),
            Write(dot_b),
            Write(text_a),
            Write(text_b)
        )
        
        # Store previous elements for transformations
        prev_middle_line = None
        prev_mid_text = None
        for i in range(iterations):
            # Calculate middle point
            mid = (x_a + x_b)/2
            y_mid = func(mid)
            mid_point = axes.coords_to_point(mid, 0)
            y_mid_point = axes.coords_to_point(mid, y_mid)
            
            # Create middle line and dot
            middle_line = Line(mid_point, y_mid_point, color=YELLOW)
            middle_dot = Dot(y_mid_point, color=YELLOW)
            mid_text = Text('Middle', color=YELLOW, font_size=17).next_to(mid_point, DOWN,buff=0.6)
            
            if prev_middle_line:
                self.play(
                    ReplacementTransform(prev_middle_line, middle_line),
                    ReplacementTransform(prev_middle_dot, middle_dot),
                    ReplacementTransform(prev_mid_text, mid_text)
                )
                self.remove(prev_middle_line, prev_middle_dot, prev_mid_text)  # Remove old elements
            else:
                self.play(
                    Create(middle_line),
                    Create(middle_dot),
                    Write(mid_text)
                )
            self.wait(1)
            prev_middle_line = middle_line
            prev_middle_dot = middle_dot
            prev_mid_text = mid_text
            
            # Calculate lambda and mu points
            x_lambda = mid - epsilon/(2**(i+1))  # Decreasing epsilon each iteration
            y_lambda = func(x_lambda)
            x_mu = mid + epsilon/(2**(i+1))
            y_mu = func(x_mu)
            
            # Create projections for lambda and mu
            lambda_line = Line(
                axes.coords_to_point(x_lambda, 0),
                axes.coords_to_point(x_lambda, y_lambda),
                color=BLUE
            )
            lambda_dot = Dot(axes.coords_to_point(x_lambda, y_lambda), color=BLUE)
            lambda_text = Tex(r'$\lambda$', color=BLUE).scale(0.8).next_to(lambda_line, DOWN)
            
            mu_line = Line(
                axes.coords_to_point(x_mu, 0),
                axes.coords_to_point(x_mu, y_mu),
                color=RED
            )
            mu_dot = Dot(axes.coords_to_point(x_mu, y_mu), color=RED)
            mu_text = Tex(r'$\mu$', color=RED).scale(0.8).next_to(mu_line, DOWN)
            
            self.play(
                Create(lambda_line),
                Create(lambda_dot),
                Create(mu_line),
                Create(mu_dot),
                Write(lambda_text),
                Write(mu_text),
                Indicate(pseudocode[1],color=BLUE,run_time=1),
                Indicate(pseudocode[2],color=RED,run_time=1)
            )
            self.wait(2)
            # Store old elements before replacing
            old_proj_a = proj_a
            old_dot_a = dot_a
            old_text_a = text_a
            old_proj_b = proj_b
            old_dot_b = dot_b
            old_text_b = text_b
            
            # Determine which interval to keep
            if y_lambda > y_mu:
                # Keep right interval (A moves to lambda)
                new_text = Text("a", font_size=25).next_to(lambda_line, DOWN)
                self.play(Indicate(pseudocode[3],color=BLUE,run_time=2))
                self.play(AnimationGroup(
                    ReplacementTransform(proj_a, lambda_line),
                    ReplacementTransform(dot_a, lambda_dot),
                    ReplacementTransform(text_a, lambda_text),
                    ReplacementTransform(lambda_text, new_text),
                    Indicate(pseudocode[4],color=BLUE,),
                    lag_ratio=0.00))
                
                x_a = x_lambda
                proj_a, dot_a, text_a = lambda_line, lambda_dot, new_text
                # Remove old A and unused mu
                self.remove(old_proj_a, old_dot_a, old_text_a,lambda_text)
                middle=VGroup(middle_dot,middle_line,mid_text)
                self.play(
                    Uncreate(mu_line),
                    Uncreate(mu_dot),
                    Unwrite(mu_text),
                    Unwrite(middle))
                
                new_graph=axes.plot(func,x_range=[x_lambda,x_b])
            else:
                self.play(Indicate(pseudocode[5],color=RED,run_time=2))
                # Keep left interval (B moves to mu)
                new_text = Text("b", font_size=25).next_to(mu_line, DOWN)
                self.play(AnimationGroup(
                    ReplacementTransform(proj_b, mu_line),
                    ReplacementTransform(dot_b, mu_dot),
                    ReplacementTransform(text_b, mu_text),
                    ReplacementTransform(mu_text, new_text),
                    Indicate(pseudocode[6],color=RED,run_time=2)))
                self.remove(mu_text)
                x_b = x_mu
                proj_b, dot_b, text_b = mu_line, mu_dot, new_text
                # Remove old B and unused lambda
                self.remove(old_proj_b, old_dot_b, old_text_b)

                middle=VGroup(middle_dot,middle_line,mid_text)
                self.play(
                    Uncreate(lambda_line),
                    Uncreate(lambda_dot),
                    Unwrite(lambda_text),
                    Unwrite(middle)
                    )
                middle=VGroup(middle_dot,middle_line,mid_text)
             
                new_graph=axes.plot(func,x_range=[x_a,x_mu])
            self.play(graph.animate.set_color(GREY),Create(new_graph))
            self.wait(1)
            self.play(Indicate(new_graph,color=WHITE))
            self.play(graph.animate.set_color(WHITE),Uncreate(new_graph))
                # After the iteration loop ends
        final_interval = VGroup(
            proj_a,
            proj_b,
            dot_a,
            dot_b,
            text_a,
            text_b
        )
        
        self.play(final_interval.animate.set_color("#ddca1c"),Indicate(pseudocode[-1],color="#ddca1c"),run_time=2)
        self.wait(2)
        self.play(*[FadeOut(obj,shift=DOWN) for obj in self.mobjects]) 




class GoldenSection(MovingCameraScene):
    def construct(self):
        # Set up axes and graph
        axes = Axes(
            x_range=[1, 6, 1],
            y_range=[0, 5, 1],
            x_length=7  # Half of default width
        ).to_edge(RIGHT)
        
        golden = Text("Golden Section",font_size=43).set_color_by_gradient(color_gradient(["#c884ff",'#9f7aea',"#6b2296"],3))
        self.play(Write(golden))
        self.wait(0.5)
        self.play(golden.animate.to_edge(UP,buff=0.17 ))
        def func(x):
            return (x-4)**2 + 1
        graph = axes.plot(func, color=WHITE,x_range=[2,6])
        # Golden ratio constant
        phi = (1 + np.sqrt(5)) / 2  
        above_pseudo=VGroup(
            MathTex(r"\bullet \text{ } \phi = \frac{1 + \sqrt{5}}{2}\approx 1.618"),
            MathTex(r"\bullet \text{ }r = \phi - 1 \approx 0.618"),
            MathTex(r"\bullet \text{ }r \text{ is basically the new } \varepsilon"),
            MathTex(r"\bullet \text{ }[a, b] \text{ is the interval where the function is unimodal}"),
            MathTex(r"\bullet \text{ }\ell \text{ is the desired precision}"),

        ).arrange(DOWN,aligned_edge=LEFT).scale(0.7)

        for i in range(0,5):

            self.play(Write(above_pseudo[i]))
            
            self.wait(0.5)
        self.play(Unwrite(above_pseudo,reverse=True))    
        
        self.wait(0.5)
        
        pseudocode= VGroup(
            Text("WHILE (b - a) ≥ l:", font="Monospace"),
            Text("\t    λ =a +(1-r)(b-a) ", font="Monospace"),
            Text("\t    μ =a +r(b-a) ", font="Monospace"),
            Text("\t    IF φ(λ) > φ(μ):", font="Monospace"),
            Text("\t\t        a = λ", font="Monospace"),
            Text("\t  \t    IF φ(λ) < φ(μ):  ", font="Monospace"),
            Text(" \t\t       b = μ", font="Monospace"),
            Text("RETURN [a, b]", font="Monospace")
        ).arrange(DOWN, aligned_edge=LEFT).scale(0.6)
        
        # Animate line by line
        self.play(Write(pseudocode))
        self.wait(1)
        rect=SurroundingRectangle(pseudocode,color="#9f7aeat")
        # Draw the rectangle (left to right)
        self.play(ShowPassingFlash(rect,run_time=2,time_width=0.7))
        #  self.play(ReplacementTransform(pseudocode_first,pseudocode_last))
        self.play(pseudocode.animate.scale(0.4/0.6).to_edge(LEFT,buff=0.5))
        self.play(Write(axes))
        self.play(Create(graph))
        # Initial points
        x_a, x_b = 2, 5
        iterations = 3  # Number of iterations to show
       # Create initial projections and labels
        def create_projection(x, label):
            y = func(x)
            start = axes.coords_to_point(x, 0)
            end = axes.coords_to_point(x, y)
            line = Line(start, end, color=WHITE)
            dot = Dot(end, color=WHITE)
            text = Text(label, font_size=25, color=WHITE).next_to(start, DOWN)
            return line, dot, text, x, y

        proj_a, dot_a, text_a, _, _ = create_projection(x_a, "a")
        proj_b, dot_b, text_b, _, _ = create_projection(x_b, "b")

        self.play(
            Write(proj_a),
            Write(proj_b),
            Write(text_a),
            Write(text_b),
            Write(dot_a),
            Write(dot_b)
        )

        # Store previous elements for transformations
        prev_lambda_line = None
        prev_mu_line = None
        prev_lambda_text = None
        prev_mu_text = None
        for i in range(iterations):
            # Calculate lambda and mu points using golden ratio
            x_lambda = x_b - (x_b - x_a)/phi
            y_lambda = func(x_lambda)
            x_mu = x_a + (x_b - x_a)/phi
            y_mu = func(x_mu)

            # Create projections for lambda and mu with dots
            lambda_line = Line(
                axes.coords_to_point(x_lambda, 0),
                axes.coords_to_point(x_lambda, y_lambda),
                color=BLUE
            )
            lambda_dot = Dot(axes.coords_to_point(x_lambda, y_lambda), color=BLUE)
            lambda_text = Tex(r'$\lambda$', color=BLUE).scale(0.8).next_to(lambda_line, DOWN)

            mu_line = Line(
                axes.coords_to_point(x_mu, 0),
                axes.coords_to_point(x_mu, y_mu),
                color=RED
            )
            mu_dot = Dot(axes.coords_to_point(x_mu, y_mu), color=RED)
            mu_text = Tex(r'$\mu$', color=RED).scale(0.8).next_to(mu_line, DOWN)
            
            # Create lambda and mu elements with lag_ratio
            self.play(
                AnimationGroup(
                    Create(lambda_line),
                    Create(mu_line),
                    lag_ratio=1
                ),
                AnimationGroup(
                    FadeIn(lambda_dot),
                    FadeIn(mu_dot),
                    lag_ratio=1
                ),
                AnimationGroup(
                    Write(lambda_text),
                    Write(mu_text),
                    lag_ratio=1
                ),
                Indicate(pseudocode[1], color=BLUE, run_time=1),
                Indicate(pseudocode[2], color=RED, run_time=1)
            )
            self.wait(2)
            if i ==2:
                self.remove(mu_temp,)    

            # Store old elements before replacing
            old_proj_a = proj_a
            old_dot_a = dot_a
            old_text_a = text_a
            old_proj_b = proj_b
            old_dot_b = dot_b
            old_text_b = text_b
            
            # Determine which interval to keep
            if y_lambda > y_mu:
                # Keep right interval (a moves to lambda)
                new_text = Text("a", font_size=25).next_to(lambda_line, DOWN)

                self.play(Indicate(pseudocode[3], color=BLUE, run_time=2))
                self.play(AnimationGroup(
                    ReplacementTransform(proj_a, lambda_line),
                    ReplacementTransform(dot_a, lambda_dot),
                    ReplacementTransform(text_a, lambda_text),
                    ReplacementTransform(lambda_text, new_text),
                    Indicate(pseudocode[4], color=BLUE),
                    lag_ratio=0.0
                ))

                x_a = x_lambda
                proj_a, dot_a, text_a = lambda_line, lambda_dot, new_text

                # Remove old a and unused mu elements
                self.remove(old_proj_a, old_dot_a, old_text_a, lambda_text)
                    
                # Create lambda_temp BEFORE using it
                lambda_temp = Tex(r'$\lambda$', color=BLUE).scale(0.8).next_to(mu_line, DOWN)

                self.play(
                    mu_line.animate.set_color(BLUE),
                    mu_dot.animate.set_color(BLUE),
                    ReplacementTransform(mu_text, lambda_temp)
                )
               
                # Create new graph for the reduced interval
                new_graph = axes.plot(func, x_range=[x_lambda, x_b])

            else:
                # Keep left interval (b moves to mu)
                new_text = Text("b", font_size=25).next_to(mu_line, DOWN)

                self.play(Indicate(pseudocode[5], color=RED, run_time=2))
                self.play(AnimationGroup(
                    ReplacementTransform(proj_b, mu_line),
                    ReplacementTransform(dot_b, mu_dot),
                    ReplacementTransform(text_b, mu_text),
                    ReplacementTransform(mu_text, new_text),
                    Indicate(pseudocode[6], color=RED),
                    lag_ratio=0.0
                ))

                x_b = x_mu
                proj_b, dot_b, text_b = mu_line, mu_dot, new_text

                # Remove old b and unused lambda elements
                self.remove(old_proj_b, old_dot_b, old_text_b, mu_text)

                # Create mu_temp BEFORE using it
                mu_temp = Tex(r'$\mu$', color=RED).scale(0.8).next_to(lambda_line, DOWN)

                self.play(
                    lambda_line.animate.set_color(RED),
                    lambda_dot.animate.set_color(RED),
                    ReplacementTransform(lambda_text, mu_temp)
                )
                self.remove(lambda_temp,lambda_text)
                # Create new graph for the reduced interval
                new_graph = axes.plot(func, x_range=[x_a, x_mu])

            # Show the reduced interval
            self.play(graph.animate.set_color(GREY), Create(new_graph))
            self.wait(1)
            self.play(Indicate(new_graph, color=WHITE))
            self.play(graph.animate.set_color(WHITE), Uncreate(new_graph))

            self.wait(0.5)

        self.wait(1)
        self.play(*[FadeOut(obj, shift=DOWN, scale=0.9) for obj in self.mobjects])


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
