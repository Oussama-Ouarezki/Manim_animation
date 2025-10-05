from manim import *
import numpy as np


class SmallGraph(Scene):
    def construct(self):
        axes=Axes()
        graph=axes.plot(lambda x:0.4*x**2,color=WHITE)
        self.play(Create(graph))
        start_point=3*LEFT+2*DOWN

        arrow=Arrow(stroke_width=6,start=start_point,end=[0,0,0],color=YELLOW_C)
        self.play(GrowArrow(arrow))

        self.wait(2)

class Intro(Scene):
    def construct(self):
        stochastic_ways=Text("Stochastic Ways",font="Comfortaa",color=PURPLE_C)
        self.play(Write(stochastic_ways))
        self.wait(1)
        self.play(Unwrite(stochastic_ways))
        
        FadeIn.set_default(shift=DOWN*0.5,run_time=1)
        
               # Title
        title = Text("Line Search", font_size=48, color=BLUE)
        self.play(Write(title))
        self.wait(1)
        self.play(title.animate.to_edge(UP))
        
        line_search_text=Text("Line search is a technique used within optimization algorithms to help us decide",font_size=22).to_edge(UP,buff=2)

        self.play(Write(line_search_text))
        self.wait(2)

        start_point=LEFT*2
        end_point=RIGHT*2
        tracker=ValueTracker(0)
        
        arrow=arrow = always_redraw(
            lambda: Arrow(
                start_point,
                RIGHT * tracker.get_value(),
                color=YELLOW,
                stroke_width=6,
                tip_length=0.2
            ).next_to(line_search_text, DOWN, buff=0.5)
        )
        brace = always_redraw(lambda: Brace(arrow, direction=DOWN))
        
        self.play( FadeIn(arrow), FadeIn(brace))
        eta_text=MathTex(r"\eta",font_size=40).next_to(brace,DOWN)
        self.play(tracker.animate.set_value(4),Write(eta_text,run_time=1), run_time=3)
        self.play(tracker.animate.set_value(2))
        self.wait(0.5)

        next_point=MathTex(r"x_{k+1}=x_{k}+\eta d_{t}").shift(DOWN)
        self.play(Write(next_point))
        self.wait(1)
        line_search_func=MathTex(r"f(x_{k}+\eta d_{t})=\phi(\eta)").shift(DOWN)
        self.play(TransformMatchingShapes(next_point,line_search_func))
        self.wait(1)
        phi_part = line_search_func[0][10:]  # Assuming \phi is the 6th element (index 5)
        self.play(Indicate(phi_part,color=RED_C,run_time=1))
        last_text=MathTex(r"\phi(\eta)").shift(DOWN)
        self.play(ReplacementTransform(line_search_func,last_text))
        self.wait(1)
        self.play(FadeOut(mob) for mob in self.mobjects)  # Fades out all objects
        

        


class FlatPlaneWithMinimum(ThreeDScene):

    def construct(self):
        # Set initial camera orientation
        self.set_camera_orientation(phi=40*DEGREES, theta=30*DEGREES)
        
        # Create axes
        axes = ThreeDAxes(
            x_range=[-10, 10, 1],
            y_range=[-10, 10, 1],
            z_range=[-2, 10, 1],
        )
        
        # Create plane
        def func(u, v):
            return 0.15*(u**2 + v**2)
            
        plane = Surface(
            lambda u, v: axes.c2p(u, v, func(u, v)),
            u_range=[-6, 6],
            v_range=[-6, 6],
            resolution=(30, 30),
            fill_opacity=0.7,
        )
        plane.set_fill(color=BLUE_E)
        plane.set_stroke(width=0.2)
        
        # Create minimum dot (properly placed on surface)
        #minimum_dot = Dot3D(point=axes.c2p(0, 0, func(0, 0)), color=RED, radius=0.15)
        
        # Create multiple line searches with different colors
        colors = [YELLOW, PURPLE, GREEN]
        line_searches = VGroup()
        
        # Different starting points (now properly on surface)
        start_points = [
            [-6, -6],
            [-6, 0],
            [0, -6],
        ]
        
        directions = [
            [1, 1],    # Toward center
            [1, 0.5],   # Diagonal
            [0.5, 1]    # Diagonal
        ]
        # After creating your line searches, add the direction text
        direction_text = VGroup(
            Tex(r'Direction Vectors $d_t$'),  # Title
            Tex(r'$[1, 1]$', color=YELLOW),    # First direction
            Tex(r'$[1, 0.5]$', color=PURPLE),   # Second direction
            Tex(r'$[0.5, 1]$', color=GREEN)     # Third direction
        ).scale(0.7).arrange(DOWN, buff=0.3, aligned_edge=LEFT)  # Reduced buff for tighter spacing
        
        # Position the text in screen space
        direction_text.to_corner(UP+LEFT, buff=0.5)  # Added some padding from corner
        
        # Add to foreground before animating
        
        
        # Animate with sequential appearance
        # self.play(
        #     LaggedStart(
        #         Write(direction_text[0]),  # Title first
        #         *[Write(direction_text[i]) for i in range(1,4)],  # Then directions
        #         lag_ratio=0.3  # Time between each element
        #     ),
        #     run_time=2
        # )
        
        # Create all line searches
        for i, (start, dir_vec) in enumerate(zip(start_points, directions)):
            # Calculate starting z-coordinate
            z_start = func(start[0], start[1])
            alpha_values = np.linspace(0, 10, 15)
            
            line_searches.add(self.create_line_search(
                axes, [*start, z_start], [*dir_vec, 0], alpha_values, colors[i%len(colors)], func
            ))
        
        # Add all elements to scene
        self.add(axes, plane)
        
        # Begin camera rotation
        self.begin_ambient_camera_rotation(rate=0.15)
        
        # Animation sequence
        self.play(Write(axes))
        self.play(Create(plane), run_time=2)
        self.wait(9)
        
        self.wait(0.5)
        i=0
        self.play(Write(direction_text[0]))
        for line_search in line_searches:
            self.play(
                Create(line_search[0]),
                LaggedStart(*[GrowFromCenter(dot) for dot in line_search[1]]),
                run_time=2
            )
            self.play(Write(direction_text[i+1]))
            i+=1
            self.wait(1)
        self.wait(21)
        self.move_camera(frame_center=[0, 0, 0], zoom=0.7, run_time=3)
        self.wait(3)
        self.stop_ambient_camera_rotation()
        self.play(Unwrite(direction_text),FadeOut(plane),FadeOut(line_searches[1]),FadeOut(line_searches[2]))
        # Calculate angles to align with [1,1,0]
        theta = -45 * DEGREES  # Rotates to face the [1,1,0] direction
        phi = 90 * DEGREES     # Looks straight down (for parallel view)

        self.move_camera(
            frame_center=[0, 0, 0],
            zoom=1,
            theta=theta,        # Set azimuthal angle
            phi=phi,            # Set polar angle
            run_time=3
        )
        self.wait(4)
        self.play(*[FadeOut(obj) for obj in self.mobjects])
        
    
    def create_line_search(self, axes, start_point, direction, alpha_values, color, func):
        """Create line search with proper surface alignment"""
        points = []
        for alpha in alpha_values:
            x = start_point[0] + alpha * direction[0]
            y = start_point[1] + alpha * direction[1]
            z = func(x, y)  # Calculate z using the same function as the plane
            points.append(axes.c2p(x, y, z))  # Convert to proper 3D coordinates
        
        # Create line
        line = VMobject()
        line.set_points_smoothly(points)
        line.set_color(color)
        line.set_stroke(width=2.5)
        
        # Create dots at key points
        key_indices = [0, -1]
        search_points = VGroup(*[
            Dot3D(
                point=points[i],
                color=color,
                radius=0.08,
                fill_opacity=0.8
            )
            for i in key_indices
        ])
        
        return VGroup(line, search_points)
    
        
    # Fade out all objects






class Overshot(Scene):
    def construct(self):
        axes = Axes(
            x_range=[-10, 10, 5],
            y_range=[0, 20, 5]
        )
        self.play(Write(axes))

        def func(x):
            return 0.15 * (x ** 2)

        graph = axes.plot(func, color=YELLOW)
        self.play(Create(graph))

        tracker = ValueTracker(-10)

        dot = Dot(color=RED, radius=0.1)
        dot.add_updater(lambda d: d.move_to(axes.c2p(tracker.get_value(), func(tracker.get_value()))))

        eta = DecimalNumber().add_updater(
            lambda m: m.set_value(10+tracker.get_value()).next_to(dot, UP)
        )

        eta_text=MathTex(r'\eta=')
        eta_text.add_updater(
            lambda m: m.set_value(10+tracker.get_value()).next_to(dot,UP,buff=0.2).shift(LEFT*1)
        )
        self.play(FadeToColor(graph, WHITE))
        self.wait(3)
        self.play(Create(dot),Create (eta),run_time=2)
        self.add(eta_text)
        self.play(tracker.animate.set_value(10), run_time=2, rate_func=rate_functions.ease_in_out_cubic)
        self.wait(1)
        over_shot=Text('overshoot',color=RED).scale(0.7).to_edge(UP)
        undershoot=Text('Undershoot',color=BLUE).scale(0.7).to_edge(UP)
        perfect_shoot=Text('Perfect',color=GREEN).scale(0.7).to_edge(UP)
        
        self.play(tracker.animate.set_value(5),Write(over_shot), run_time=2, rate_func=rate_functions.ease_in_out_cubic)
        self.wait(4)
        self.play(tracker.animate.set_value(-5),ReplacementTransform(over_shot,undershoot), run_time=2, rate_func=rate_functions.ease_in_out_cubic)
        self.wait(4)
        self.play(tracker.animate.set_value(0),ReplacementTransform(undershoot,perfect_shoot), run_time=2, rate_func=rate_functions.ease_in_out_cubic)
        self.wait(2)
        all_obj=VGroup(perfect_shoot,eta_text,dot,eta,graph,axes)
        self.play(Unwrite(all_obj))

class LinearSearch(Scene):
    def construct(self):
        # Root node
        root = Tex("Line Search Methods").to_edge(UP)
        FadeIn.set_default(shift=DOWN,run_time=0.5)
        # Child nodes
        exact = Tex("Exact").next_to(root, DOWN + LEFT, buff=1).shift(DOWN*1)
        inexact_text = Tex("Inexact").next_to(root, DOWN + RIGHT, buff=1).shift(DOWN*1)
        
        # Lines connecting root to children
        line_to_exact = Line(root.get_bottom(), exact.get_top()).shift(DOWN*0.1)
        line_to_inexact = Line(root.get_bottom(), inexact_text.get_top()).shift(DOWN*0.1)
        
        # Add all to the scene
        self.play(Write(root))
        self.wait(3)
        self.play(Write( exact),Create( line_to_exact))
        
        self.wait(4)

        optimal_eta = VGroup(
            MathTex(r"\text{Closed-form: } \eta^* = \arg\min_{\eta \geq 0} f(x_k + \eta d_k)"),
            MathTex(r"\hspace{1cm}\bullet \text{Quadratic form: } \eta^* = -\frac{\nabla f(x_k)^T d_k}{d_k^T Q d_k}").shift(RIGHT*0.5),
            MathTex(r"\text{Approximation methods}:"),
            MathTex(r"\quad \bullet Bisection").shift(RIGHT*1),
            MathTex(r"\hspace{1cm} \bullet Golden-section").shift(RIGHT*1)
        ).arrange(
            DOWN,
            aligned_edge=LEFT,
            buff=0.3
        ).scale(0.8).to_edge(LEFT).shift(DOWN*1.5)
        optimal_eta[1].shift(RIGHT*0.7)
        optimal_eta[-2].shift(RIGHT*0.7)
        optimal_eta[-1].shift(RIGHT*0.7)

        for i in range(0,5):
            self.play(Write(optimal_eta[i]))
            if i==0 or i==2:
                self.wait(5)
            else:
                self.wait(2)

        inexact = VGroup(
            
            MathTex(r"\quad \bullet \text{Wolfe conditionsn}").shift(RIGHT*1),
            MathTex(r"\hspace{1cm} \bullet \text{Armijo rule}").shift(RIGHT*1)
        ).arrange(
            DOWN,
            aligned_edge=LEFT,
            buff=0.3
        ).scale(0.8).to_edge(RIGHT).shift(DOWN*0.6)

        self.play(Write(inexact_text),Create(line_to_inexact))
        self.wait(2)
        self.play(Write(inexact[0]))
        self.wait(1)
        self.play(Write(inexact[1]))
        self.wait(3)
        
