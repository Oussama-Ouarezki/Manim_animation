
from manim import *

#config.background_color = "#0f0f1a" # Dark purple-black background

#ParametricFunction.set_default(color="#AFEEEE") 
#Axes.set_default(axis_config={"color": "#9f7aea"}) # Purple axes




class Introo(Scene):
    def construct(self):

        
        
        
        bisection=Text("Bisection")
        self.play(Write(bisection))
        self.wait(1)
        
        self.play(bisection.animate.move_to([0,3,0]))
        self.wait(1)
        next_step=MathTex(r"x_{k+1}=x_k+ \eta d_t")
        next_step_g=VGroup(
            MathTex(r"x_{k+1}=x_k+"),
            MathTex(r"\eta"),
            MathTex(r"d_t")
        ).arrange()
        self.play(Write(next_step_g))
        self.wait(1)

        self.play(Indicate(next_step_g[1]),color=RED,run_time=1)
        
        #self.play(*[FadeOut(obj) for obj in self.mobjects])
        
        left_func=MathTex(r")= \phi(\eta)").next_to(next_step_g,RIGHT)
        right_func=MathTex(r"f(").next_to(next_step_g,LEFT)
        full_equation=VGroup(right_func,next_step_g,left_func)

        self.play(FadeIn(left_func,shift=RIGHT),FadeIn(right_func,shift=LEFT))

        self.wait(1)
        self.play(*[FadeOut(obj) for obj in self.mobjects])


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
        dot_a=Dot(color=RED).move_to(projection_a,UP)
        

        self.play(MoveAlongPath(dot_a,path_a,run_time=4),Indicate(derivative[0],run_time=4,color=RED))

        
        path_b=axes.plot(func,x_range=[0,1],color=WHITE)
        dot_b=Dot(color=BLUE).move_to(dot_a)
        self.play(ReplacementTransform(dot_a,dot_b))

        self.play(MoveAlongPath(dot_b,path_b,run_time=4),Indicate(derivative[1],run_time=4,color=BLUE))

        self.wait(1)
        
        
        self.play(*[FadeOut(obj) for obj in self.mobjects])
        
        
                
        




        





class Bisection(Scene):
    def construct(self):
        # Set up axes and graph
        axes = Axes(
            x_range=[1, 6, 1],
            y_range=[0, 5, 1],x_length=7  # Half of default width
            
        ).to_edge(RIGHT)
        self.play(Write(axes))
        
        def func(x):
            return (x-4)**2 + 1
        graph = axes.plot(func,)
        self.play(Create(graph))

        pseudocode = VGroup(
            Text("WHILE (b - a) ≥ l:", font="Monospace"),
            Text("\t    λ = (a + b)/2 - ε", font="Monospace"),
            Text("\t    μ = (a + b)/2 + ε", font="Monospace"),
            Text("\t    IF φ(λ) > φ(μ):", font="Monospace"),
            Text("\t\t        a = λ", font="Monospace"),
            Text("\t    ELSE:", font="Monospace"),
            Text(" \t\t       b = μ", font="Monospace"),
            Text("RETURN [a, b]", font="Monospace")
        ).arrange(DOWN, aligned_edge=LEFT).scale(0.4).to_edge(LEFT, buff=0.5)
        
        # Animate line by line
        self.play(Write(pseudocode))
        
        # Initial points
        x_a, x_b = 2, 5
        epsilon = 1
        iterations = 1  # Number of iterations to show
        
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
            
            # Create middle line
            middle_line = Line(mid_point, y_mid_point, color=YELLOW)
            mid_text = Text('Middle', color=YELLOW, font_size=17).next_to(mid_point, DOWN,buff=0.6)
            
            if prev_middle_line:
                self.play(
                    ReplacementTransform(prev_middle_line, middle_line),
                    ReplacementTransform(prev_mid_text, mid_text)
                )
                self.remove(prev_middle_line, prev_mid_text)  # Remove old elements
            else:
                self.play(
                    Create(middle_line),
                    Write(mid_text)
                )
            self.wait(1)
            prev_middle_line = middle_line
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
            lambda_text = Tex(r'$\lambda$', color=BLUE).scale(0.8).next_to(lambda_line, DOWN)
            
            mu_line = Line(
                axes.coords_to_point(x_mu, 0),
                axes.coords_to_point(x_mu, y_mu),
                color=RED
            )
            mu_text = Tex(r'$\mu$', color=RED).scale(0.8).next_to(mu_line, DOWN)
            
            self.play(
                Create(lambda_line),
                Create(mu_line),
                Write(lambda_text),
                Write(mu_text),Indicate(pseudocode[1],color=BLUE,run_time=1),Indicate(pseudocode[2],color=RED,run_time=1)
            )
            self.wait(2)
            # Store old elements before replacing
            old_proj_a = proj_a
            old_text_a = text_a
            old_proj_b = proj_b
            old_text_b = text_b
            
            # Determine which interval to keep
            if y_lambda > y_mu:
                # Keep right interval (A moves to lambda)
                new_text = Text("a", font_size=25).next_to(lambda_line, DOWN)
                self.play(Indicate(pseudocode[3],color=BLUE,run_time=2))
                self.play(
                    ReplacementTransform(proj_a, lambda_line),
                    ReplacementTransform(text_a, lambda_text),
                    ReplacementTransform(lambda_text, new_text),Indicate(pseudocode[4],color=BLUE,run_time=2)
                )
                
                self.remove(lambda_text)
                x_a = x_lambda
                proj_a, text_a = lambda_line, new_text
                # Remove old A and unused mu
                self.remove(old_proj_a, old_text_a)
                self.play(
                    Uncreate(mu_line),
                    Unwrite(mu_text))
            else:
                self.play(Indicate(pseudocode[5],color=RED,run_time=2))
                # Keep left interval (B moves to mu)
                new_text = Text("b", font_size=25).next_to(mu_line, DOWN)
                self.play(
                    ReplacementTransform(proj_b, mu_line),
                    ReplacementTransform(text_b, mu_text),
                    ReplacementTransform(mu_text, new_text),Indicate(pseudocode[6],color=RED,run_time=2)
                )
                self.remove(mu_text)
                x_b = x_mu
                proj_b, text_b = mu_line, new_text
                # Remove old B and unused lambda
                self.remove(old_proj_b, old_text_b)
                self.play(
                    Uncreate(lambda_line),
                    Unwrite(lambda_text))
            
            self.wait(0.5)
        
        self.wait(2)
      
        




class GoldenSection(Scene):
    def construct(self):
        # Set up axes and graph
        axes = Axes(
            x_range=[1, 6, 1],
            y_range=[0, 5, 1],
            x_length=7  # Half of default width
        ).to_edge(RIGHT)
        self.play(Write(axes))
        
        def func(x):
            return (x-4)**2 + 1
        graph = axes.plot(func, color=WHITE)
        self.play(Create(graph))

        # Golden ratio constant
        phi = (1 + np.sqrt(5)) / 2
        
        pseudocode = VGroup(
            Text("WHILE (b - a) ≥ l:", font="Monospace"),
            Text("\t    λ = b - (b - a)/φ", font="Monospace"),
            Text("\t    μ = a + (b - a)/φ", font="Monospace"),
            Text("\t    IF φ(λ) > φ(μ):", font="Monospace"),
            Text("\t\t        a = λ", font="Monospace"),
            Text("\t    ELSE:", font="Monospace"),
            Text(" \t\t       b = μ", font="Monospace"),
            Text("RETURN [a, b]", font="Monospace")
        ).arrange(DOWN, aligned_edge=LEFT).scale(0.4).to_edge(LEFT, buff=0.5)
        
        # Animate line by line
        self.play(Write(pseudocode))
        
        # Initial points
        x_a, x_b = 2, 5
        iterations = 4  # Number of iterations to show
        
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
            Write(text_b)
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
            
            # Create projections for lambda and mu
            lambda_line = Line(
                axes.coords_to_point(x_lambda, 0),
                axes.coords_to_point(x_lambda, y_lambda),
                color=BLUE
            )
            lambda_text = Tex(r'$\lambda$', color=BLUE).scale(0.8).next_to(lambda_line, DOWN)
            
            mu_line = Line(
                axes.coords_to_point(x_mu, 0),
                axes.coords_to_point(x_mu, y_mu),
                color=RED
            )
            mu_text = Tex(r'$\mu$', color=RED).scale(0.8).next_to(mu_line, DOWN)
            
            self.play(
                Create(lambda_line),
                Create(mu_line),
                Write(lambda_text),
                Write(mu_text),
                Indicate(pseudocode[1], color=BLUE, run_time=1),
                Indicate(pseudocode[2], color=RED, run_time=1)
            )
            self.wait(2)
            
            # Store old elements before replacing
            old_proj_a = proj_a
            old_text_a = text_a
            old_proj_b = proj_b
            old_text_b = text_b
            
            # Determine which interval to keep
            if y_lambda > y_mu:
                # Keep right interval (a moves to lambda)
                new_text = Text("a", font_size=25).next_to(lambda_line, DOWN)
                self.play(Indicate(pseudocode[3], color=BLUE, run_time=2))
                self.play(
                    ReplacementTransform(proj_a, lambda_line),
                    ReplacementTransform(text_a, lambda_text),
                    ReplacementTransform(lambda_text, new_text),
                    Indicate(pseudocode[4], color=BLUE, run_time=2),
                    FadeOut(lambda_text)
                )
                
                self.remove(lambda_text)
                x_a = x_lambda
                proj_a, text_a = lambda_line, new_text
                # Remove old a and unused mu
                self.remove(old_proj_a, old_text_a)
                self.play(
                    Uncreate(mu_line),
                    Unwrite(mu_text))
            else:
                self.play(Indicate(pseudocode[5], color=RED, run_time=2))
                # Keep left interval (b moves to mu)
                new_text = Text("b", font_size=25).next_to(mu_line, DOWN)
                self.play(
                    ReplacementTransform(proj_b, mu_line),
                    ReplacementTransform(text_b, mu_text),
                    ReplacementTransform(mu_text, new_text),
                    Indicate(pseudocode[6], color=RED, run_time=2)
                )
                self.remove(mu_text)
                x_b = x_mu
                proj_b, text_b = mu_line, new_text
                # Remove old b and unused lambda
                self.remove(old_proj_b, old_text_b)
                self.play(
                    Uncreate(lambda_line),
                    Unwrite(lambda_text))
            
            self.wait(0.5)
        c=CircleGlow(circle_color=PURPLE,glow_colors=[PURPLE],glow_radius=5)
        self.add(c)
        self.wait(2)

from manim import *
import numpy as np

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