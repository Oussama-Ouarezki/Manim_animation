from manim import *
import sympy as sp
FadeOut.set_default(shift=DOWN,run_time=0.5)

from scipy.optimize import brentq
import numpy as np

# Set global defaults (applies to all scenes)
config.background_color = "#0f0f1a"  # Dark purple-black background

# Default text color for all text/math
Text.set_default(color="#4fd1c5")     # White text
MathTex.set_default(color="#9f7aea")  # White math
DecimalNumber.set_default(color="#9f7aea")  # For numbers

# Default graph/axes colors
ParametricFunction.set_default(color="#9f7aea")







class Intro(Scene):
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
        
         
        
        
        bisection = Text("Armijo backtracking")
        self.play(Write(bisection))
        self.wait(1)
        
        self.play(bisection.animate.move_to([0, 3, 0]))
        self.wait(1)
        self.wait(2)
        armijo_rule = MathTex(
            r'f(x_k + \eta d_k) \leq f(x_k) + \eta \beta  \nabla f(x_k)^T d_k',
            font_size=34
        ).scale(1.2).set_color_by_gradient(PURPLE_E, PURPLE_B, BLUE_E)

        self.play(Write(armijo_rule))
        self.wait(1)
        
        self.play(armijo_rule.animate.next_to(bisection, DOWN*2))
        
        group_phi = VGroup(
            MathTex(r'\phi(\eta)=f(x_k + \eta d_k)'),
            MathTex(r'\phi(0)=f(x_k + 0 \cdot d_k)'),
            MathTex(r'\phi(0)=f(x_k)')
        ).scale(0.9)
        
        self.wait(1)
        self.play(Write(group_phi[0]))
        self.wait(0.5)
        copy_text = group_phi[0].copy()
        self.play(copy_text.animate.to_edge(LEFT))
        self.wait(0.5)
        
        for i in range(0, 2):
            self.play(TransformMatchingShapes(group_phi[i], group_phi[i+1]))
            self.wait(1)
            if i == 1:
                self.play(group_phi[i+1].animate.next_to(copy_text, DOWN))
        
        group_phi_derivative = VGroup(
            MathTex(r"\phi(\eta)=f(x_k + \eta d_k)"),
            MathTex(r"\phi'(\eta)=\nabla f(x_k + \eta d_k)^T d_k"),
            MathTex(r"\phi'(0)=\nabla f(x_k + 0 \cdot d_k)^T d_k"),
            MathTex(r"\phi'(0)=\nabla f(x_k)^T d_k")
        ).scale(0.9)
        
        self.play(Write(group_phi_derivative[0]))
        for i in range(0, 3):
            self.play(TransformMatchingShapes(group_phi_derivative[i], group_phi_derivative[i+1]))
            self.wait(1)
            if i == 2:
                self.play(group_phi_derivative[i+1].animate.next_to(group_phi[-1], DOWN))
        
        self.wait(0.5)
        self.play(armijo_rule.animate.move_to([3, 0, 0]))
        self.wait(1)
        
        phi_comp = VGroup(
            copy_text,
            group_phi[2],
            group_phi_derivative[3]
        )
        
        new_armijo_rule = MathTex(r"\phi(\eta) \leq \phi(0) + \beta \eta \phi'(0)").set_color_by_gradient("#89CFF0", "#FFB6C1")
        self.play(
            ReplacementTransform(armijo_rule, new_armijo_rule),
            ReplacementTransform(phi_comp, new_armijo_rule)
        )
        
        self.wait(1)

        surr=SurroundingRectangle(new_armijo_rule,corner_radius=0.1,stroke_width=2)
        surr.set_color_by_gradient("#FF9AA2", "#A2E1DB")  # Light Red → Pale Teal

        self.play(Create(surr))
        self.play(Indicate(surr,color=RED_B))

        self.wait(1)
        self.next_section()
        



class ArmijoPlot(MovingCameraScene):
    
    def construct(self):
        # User-provided parameters
        x_val = 1                     # starting point
        d_val = -1                    # descent direction
        beta = 0.1
        tau = 1.8
        
        # Define the function symbolically
        x_sym = sp.symbols('x')
        f_sym = x_sym**2 + 1          # objective function
        
        # Calculate derivatives symbolically
        f_prime_sym = sp.diff(f_sym, x_sym)
        
        # Convert to numerical functions
        f = sp.lambdify(x_sym, f_sym, 'numpy')
        f_prime = sp.lambdify(x_sym, f_prime_sym, 'numpy')
        
        # Define phi and its derivative
        def phi(alpha): 
            return f(x_val + alpha * d_val)
        
        def phi_grad(alpha): 
            return f_prime(x_val + alpha * d_val) * d_val
        
        # Initial values
        phi_0 = phi(0)
        phi_prime_0 = phi_grad(0)
        
        # Calculate optimal alpha (where phi'(alpha) = 0)
        alpha_sym = sp.symbols('α')
        equation = sp.diff(f_sym.subs(x_sym, x_val + alpha_sym * d_val), alpha_sym)
        alpha_star = float(sp.solve(equation, alpha_sym)[0])
        
        # Create axes
        axes = Axes(
            x_range=[0, 3, 0.5],
            y_range=[0, 3, 0.5],
            x_length=8,
            y_length=5,
            axis_config={"color": GREY},
            tips=False
        ).to_edge(UP).add_coordinates()
        
        # Plot φ(α)
        phi_graph = axes.plot(phi, x_range=[0, 2.5], use_smoothing=True).set_color(BLUE)
        
        # Create beta value display with red numeric value
        beta_value = DecimalNumber(beta, num_decimal_places=2, color=RED)
        beta_label = MathTex(r"\beta =", color=RED).next_to(axes, RIGHT, buff=0.5)
        beta_display = VGroup(beta_label, beta_value).arrange(RIGHT).next_to(axes, RIGHT, buff=0.5)
        
        # Plot line: φ(0) + β φ'(0) α
        linear_approx = lambda a: phi_0 + beta * phi_prime_0 * a
        line_graph = axes.plot(linear_approx, color=RED, x_range=[0, 2.5])
        
        # Make line_graph updatable
        beta_tracker = ValueTracker(beta)
        line_graph.add_updater(lambda m: m.become(
            axes.plot(
                lambda a: phi_0 + beta_tracker.get_value() * phi_prime_0 * a, 
                color=RED, 
                x_range=[0, 2.5]
            )
        ))
        
        # Create brace for acceptable region with extra buff DOWN
        brace = Brace(Line(axes.c2p(0,0), axes.c2p(0,0)), DOWN, color=WHITE, buff=0.7)  # Increased buff
        brace_label = MathTex(r"\text{Acceptable } \eta", font_size=30).next_to(brace, DOWN, buff=0.15)
        brace_group = VGroup(brace, brace_label)
        
        # Function to find intersection point
        def find_intersection(beta_val):
            alpha_test = np.linspace(0, 2.5, 100)
            for a in alpha_test:
                if phi(a) > phi_0 + beta_val * phi_prime_0 * a:
                    return a
            return 2.5
        
        # Update brace when beta changes
        def update_brace(b):
            current_beta = beta_tracker.get_value()
            alpha_max = find_intersection(current_beta)
            new_brace = Brace(Line(axes.c2p(0,0), axes.c2p(alpha_max,0)), DOWN, color=WHITE, buff=0.7)
            new_label = MathTex(r"\text{Acceptable } \eta", font_size=30).next_to(new_brace, DOWN, buff=0.15)
            b.become(VGroup(new_brace, new_label))
        
        brace_group.add_updater(update_brace)
        
        # Labels
        phi_label = MathTex(r"\phi(\eta)", color=BLUE).next_to(phi_graph, DOWN)
        line_label = MathTex(r"\phi(0) + \beta \phi'(0)\eta", color=RED).next_to(line_graph, UP)
        
        # Pseudocode
        pseudocode = VGroup(
            MathTex(r"\eta=1", font_size=34),
            MathTex(r"\beta=0.1", font_size=34),
            MathTex(r"\tau=0.5", font_size=34),

            MathTex(r"\text{While } f(x + \eta d) > f(x) + \beta \eta \nabla f(x)^T d:", font_size=34),
            MathTex(r"\quad \eta = \tau \cdot \eta", font_size=34)
        ).arrange(DOWN, aligned_edge=LEFT)
        
        # Animation sequence
        self.play(Create(axes))
        self.play(Create(phi_graph), Write(phi_label))
        self.wait(1)
        
        self.play(Write(beta_display))
        self.play(Create(line_graph), Write(line_label))
        self.play(FadeIn(brace_group))
        self.wait(1)
        
        # Animate beta changes
        new_beta_values = [0.2, 0.3, 0.4, 0.5, 0.1]
        for new_beta in new_beta_values:
            self.play(
                beta_tracker.animate.set_value(new_beta),
                ChangeDecimalToValue(beta_value, new_beta),
                run_time=1
            )
            self.wait(0.5)
        
        self.wait(1)
        
        # Unwrite the brace and text at the end
        self.play(FadeOut(brace_group), run_time=1.5)
        self.wait(1)
        #return # ! here is the stop
        s=Square().shift(LEFT*2.5)
        self.play(Unwrite(beta_display))
        FadeIn.set_default(shift=LEFT,run_time=1)
        self.play(self.camera.frame.animate.move_to(s),FadeIn(pseudocode.shift(LEFT*6).shift(DOWN*1.6))) 
        # Shift camera right by 2 units
        alpha = 2.25
        
        self.wait(2)
        # Create trackers for both alpha values
        sufficient_tracker = ValueTracker(alpha)
        phi_tracker = ValueTracker(alpha)

        # Create dots (will be updated by trackers)
        sufficient_dot = Dot(color=RED_E)
        phi_dot = Dot(color=BLUE_C)

        # Value labels
        sufficient_label = DecimalNumber(color=WHITE).scale(0.7)
        phi_label = DecimalNumber(color=WHITE).scale(0.7)

        # Create all lines as updatable mobjects
        sufficient_vertical = DashedLine(color=RED_E)
        phi_vertical = DashedLine(color=BLUE_C)
        sufficient_horizontal = DashedLine(color=RED_E)
        phi_horizontal = DashedLine(color=BLUE_C)

        # Updater functions
        def update_sufficient(mob):
            a = sufficient_tracker.get_value()
            point = axes.c2p(a, linear_approx(a))
            mob.move_to(point)
            sufficient_label.set_value(linear_approx(a))
            sufficient_label.next_to(point, UP, buff=0.1)
            
            # Update vertical line
            v_start = axes.c2p(a, axes.y_range[0])
            v_end = axes.c2p(a, linear_approx(a))
            sufficient_vertical.put_start_and_end_on(v_start, v_end)
            
            # Update horizontal line
            h_start = axes.c2p(0, linear_approx(a))
            h_end = axes.c2p(a, linear_approx(a))
            sufficient_horizontal.put_start_and_end_on(h_start, h_end)

        def update_phi(mob):
            a = phi_tracker.get_value()
            point = axes.c2p(a, phi(a))
            mob.move_to(point)
            phi_label.set_value(phi(a))
            phi_label.next_to(point, UP, buff=0.1)
            
            # Update vertical line
            v_start = axes.c2p(a, axes.y_range[0])
            v_end = axes.c2p(a, phi(a))
            phi_vertical.put_start_and_end_on(v_start, v_end)
            
            # Update horizontal line
            h_start = axes.c2p(0, phi(a))
            h_end = axes.c2p(a, phi(a))
            phi_horizontal.put_start_and_end_on(h_start, h_end)

        # Add updaters
        sufficient_dot.add_updater(update_sufficient)
        phi_dot.add_updater(update_phi)
        sufficient_vertical.add_updater(lambda m: m)
        phi_vertical.add_updater(lambda m: m)
        sufficient_horizontal.add_updater(lambda m: m)
        phi_horizontal.add_updater(lambda m: m)

        # Initial creation (forces first update)
        sufficient_tracker.set_value(alpha)
        phi_tracker.set_value(alpha)

        self.play(
            Create(sufficient_vertical),
            Create(phi_vertical),
            Create(sufficient_horizontal),
            Create(phi_horizontal),
            Create(sufficient_dot),
            Create(phi_dot),
            
        )
        self.play(Write(sufficient_label),Write(phi_label))
                  
                  

        # Animation loop
        while phi(phi_tracker.get_value()) > linear_approx(sufficient_tracker.get_value()):
            new_alpha = sufficient_tracker.get_value() / 2
            self.play(Indicate(pseudocode[-2],color=YELLOW_C,run_time=1))
            self.wait(2)
            # Animate both trackers together
            self.play(
                sufficient_tracker.animate.set_value(new_alpha),
                phi_tracker.animate.set_value(new_alpha),Indicate(pseudocode[-1],color=YELLOW_C),
                run_time=2.5
            )
            
            self.wait(0.5)

        # Clean up
        sufficient_dot.clear_updaters()
        phi_dot.clear_updaters()
        sufficient_vertical.clear_updaters()
        phi_vertical.clear_updaters()
        sufficient_horizontal.clear_updaters()
        phi_horizontal.clear_updaters()
        list_unwrite=[pseudocode,phi_graph,phi_label,sufficient_dot,sufficient_horizontal,sufficient_label,sufficient_tracker,sufficient_vertical,phi_dot,phi_horizontal,phi_vertical]
        FadeOut.set_default(shift=DOWN,run_time=0.5)
        
        self.play(Unwrite(pseudocode),Unwrite(phi_graph),Unwrite(phi_label),Unwrite(sufficient_label),Unwrite(line_graph))
        
        self.play(*[FadeOut(obj) for obj in self.mobjects])
        self.wait(2)




class Compar(Scene):
    def construct(self):
        # User-provided parameters
        x_sym = sp.symbols('x')
        f_sym = 0.8*(x_sym**2) + 1  # quadratic function for better visualization

        
        # Calculate derivatives symbolically
        f_prime_sym = sp.diff(f_sym, x_sym)
        
        # Convert to numerical functions
        f = sp.lambdify(x_sym, f_sym, 'numpy')
        f_prime = sp.lambdify(x_sym, f_prime_sym, 'numpy')
        
        # Initial values
        x_val_tracker = ValueTracker(-2.5)  # Start from x=2
        beta = 0.3
        tau = 0.5
        
        # Create axes
        axes = Axes(
            x_range=[0, 1, 0.2],
            y_range=[0, 6, 1],
            x_length=6,
            y_length=5,
            axis_config={"color": GREY},
            tips=False
        ).to_edge(RIGHT).add_coordinates()
        
        axes1 = Axes(
            x_range=[-2.5, 2.5, 1],
            y_range=[0, 8, 1],
            x_length=6,
            y_length=5,
            axis_config={"color": GREY},
            tips=False
        ).to_edge(LEFT).add_coordinates()

        # Plot the function
        function_graph = axes1.plot(f, color=BLUE, x_range=[-2.5, 2.5])
        self.play(Create(axes), Create(axes1), Create(function_graph))
        
        # Initial point on function graph
        dot_func_point = Dot(color=RED)
        dot_func_point.add_updater(
            lambda m: m.move_to(axes1.c2p(
                x_val_tracker.get_value(), 
                f(x_val_tracker.get_value())
            ))
        )
        self.add(dot_func_point)
        x_val=x_val_tracker.get_value()
        d_val = -f_prime(x_val)
        # Add title
        title = Text("Gradient Descent with Armijo Rule", font_size=24).to_edge(UP)
        self.play(Write(title))
        def phi(alpha): 
            return f(x_val + alpha * d_val) 

        phi_graph = axes.plot(phi, color=BLUE, x_range=[0, 1])
        self.play(Create(phi_graph))
        self.wait(3)
        self.play(Indicate(dot_func_point,color=BLUE_C),Indicate(function_graph,color=BLUE_C),Indicate(phi_graph,color=BLUE_C),run_time=2)
        # Main optimization loop - 3 iterations
        
        self.wait(1)
        self.play(Uncreate(phi_graph))
        self.wait(1)
        for iteration in range(3):
            x_val = x_val_tracker.get_value()
            
            # Calculate descent direction
            d_val = -f_prime(x_val)
            
            # Define phi and its derivative for current x_val
            def phi(alpha): 
                return f(x_val + alpha * d_val)
            
            def phi_grad(alpha): 
                return f_prime(x_val + alpha * d_val) * d_val
            
            # Initial values for phi
            phi_0 = phi(0)
            phi_prime_0 = phi_grad(0)
            
            # Plot φ(α)
            phi_graph = axes.plot(phi, color=BLUE, x_range=[0, 1])
            
            # Plot line: φ(0) + β φ'(0) α
            linear_approx = lambda a: phi_0 + beta * phi_prime_0 * a
            line_graph = axes.plot(linear_approx, color=RED, x_range=[0, 1])
            
            # Graph labels
            phi_label = MathTex(r"\phi(\eta)", color=BLUE).next_to(phi_graph, DOWN, buff=0.1)
            line_label = MathTex(r"\phi(0) + \beta \phi'(0)\eta", color=RED).next_to(line_graph, UP, buff=0.1)
            
            # Initialize trackers and dots
            alpha = 1.0
            sufficient_tracker = ValueTracker(alpha)
            phi_tracker = ValueTracker(alpha)
            
            #sufficient_dot = Dot(color=RED_E)
            #phi_dot = Dot(color=BLUE_C)
            
            # Value labels
            sufficient_label = DecimalNumber(linear_approx(alpha), color=RED_E).scale(0.7)
            phi_label_num = DecimalNumber(phi(alpha), color=BLUE_C).scale(0.7)
            
            # Create all lines using always_redraw
            sufficient_vertical = always_redraw(lambda: DashedLine(
                start=axes.c2p(sufficient_tracker.get_value(), axes.y_range[0]),
                end=axes.c2p(sufficient_tracker.get_value(), linear_approx(sufficient_tracker.get_value())),
                color=RED_E
            ))
            
            sufficient_horizontal = always_redraw(lambda: DashedLine(
                start=axes.c2p(0, linear_approx(sufficient_tracker.get_value())),
                end=axes.c2p(sufficient_tracker.get_value(), linear_approx(sufficient_tracker.get_value())),
                color=RED_E
            ))
            
            phi_vertical = always_redraw(lambda: DashedLine(
                start=axes.c2p(phi_tracker.get_value(), axes.y_range[0]),
                end=axes.c2p(phi_tracker.get_value(), phi(phi_tracker.get_value())),
                color=BLUE_C
            ))
            
            phi_horizontal = always_redraw(lambda: DashedLine(
                start=axes.c2p(0, phi(phi_tracker.get_value())),
                end=axes.c2p(phi_tracker.get_value(), phi(phi_tracker.get_value())),
                color=BLUE_C
            ))
            
            # Updater functions for the labels
            def update_sufficient_label(label):
                a = sufficient_tracker.get_value()
                label.set_value(linear_approx(a))
                label.next_to(axes.c2p(a, linear_approx(a)), UP, buff=0.1)
            
            def update_phi_label(label):
                a = phi_tracker.get_value()
                label.set_value(phi(a))
                label.next_to(axes.c2p(a, phi(a)), UP, buff=0.1)
            
            # Add updaters
            sufficient_label.add_updater(update_sufficient_label)
            phi_label_num.add_updater(update_phi_label)
            
            # Create all elements for this iteration
            self.play(
                Create(phi_graph),
                Create(line_graph),
                Write(phi_label),
                Write(line_label),
                Create(sufficient_vertical),
                Create(sufficient_horizontal),
                Create(phi_vertical),
                Create(phi_horizontal),
                #Create(sufficient_dot),
                #Create(phi_dot),
                FadeIn(sufficient_label),
                FadeIn(phi_label_num)
            )
            self.wait(1)
            
            # Line search animation
            new_alpha = alpha
            for _ in range(3):  # Max 3 backtracking steps
                if phi(phi_tracker.get_value()) > linear_approx(sufficient_tracker.get_value()):
                    new_alpha = sufficient_tracker.get_value() * tau
                    
                    self.play(
                        sufficient_tracker.animate.set_value(new_alpha),
                        phi_tracker.animate.set_value(new_alpha),
                        run_time=1.0
                    )
                    self.wait(1)
                else:
                    break
            
            # Update x_val for next iteration
            new_x_val = x_val + new_alpha * d_val
            self.play(x_val_tracker.animate.set_value(new_x_val))
            
            # Clean up this iteration's elements
            self.play(
                *[FadeOut(mob) for mob in [
                    phi_graph,
                    line_graph,
                    phi_label,
                    line_label,
                    sufficient_vertical,
                    sufficient_horizontal,
                    phi_vertical,
                    phi_horizontal,
                    #sufficient_dot,
                    # phi_dot,
                    sufficient_label,
                    phi_label_num
                ]]
            )
            
            # Clear all updaters before next iteration
            sufficient_label.clear_updaters()
            phi_label_num.clear_updaters()
       


