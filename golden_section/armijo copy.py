from manim import *
from sympy import symbols, diff, lambdify, solve  # Added solve to imports
import sympy as sp
class ArmijoPlot(Scene):


    def construct(self):
        # User-provided parameters
        x_val = 1                     # starting point
        d_val = -1                    # descent direction
        beta = 0.1
        tau = 1.8
        
        # Define the function symbolically
        x_sym = symbols('x')
        f_sym = x_sym**2 + 1          # objective function
        
        # Calculate derivatives symbolically
        f_prime_sym = diff(f_sym, x_sym)
        
        # Convert to numerical functions
        f = lambdify(x_sym, f_sym, 'numpy')
        f_prime = lambdify(x_sym, f_prime_sym, 'numpy')
        
        # Define phi and its derivative
        def phi(alpha): 
            return f(x_val + alpha * d_val)
        
        def phi_grad(alpha): 
            return f_prime(x_val + alpha * d_val) * d_val
        
        # Initial values
        phi_0 = phi(0)
        phi_prime_0 = phi_grad(0)
        
        # Calculate optimal alpha (where phi'(alpha) = 0)
        # Solve symbolically: f'(x + αd)*d = 0
        alpha_sym = symbols('α')
        equation = diff(f_sym.subs(x_sym, x_val + alpha_sym * d_val), alpha_sym)
        alpha_star = float(solve(equation, alpha_sym)[0])
        
        # Create axes
        axes = Axes(
            x_range=[0, 3, 0.5],  # Automatically adjust x-range
            y_range=[0, 3, 0.5],
            x_length=8,
            y_length=5,
            axis_config={"color": GREY},
            tips=False
        ).to_edge(UP).add_coordinates()
        
        # Plot φ(α)
        phi_graph = axes.plot(phi, color=BLUE, x_range=[0, 2.5], use_smoothing=True)
        
        # Plot line: φ(0) + β φ'(0) α
        linear_approx = lambda a: phi_0 + beta * phi_prime_0 * a
        line_graph = axes.plot(linear_approx, color=RED, x_range=[0, 2.5])
        
        # Vertical lines for α*, τ
        
        tau_line = axes.get_vertical_line(
            axes.c2p(tau, phi(tau)), color=GREEN, line_func=DashedLine
        )
        
        # Labels
        phi_label = MathTex(r"\phi(\alpha)", color=BLUE).next_to(phi_graph, DOWN)
        line_label = MathTex(r"\phi(0) + \beta \phi'(0)\alpha", color=RED).next_to(line_graph, UP)
        

        # region text
        pseudocode = VGroup(
            Text("While  f(x+\eta*d)> f(x)+\eta  gradf(x)^{T}d:",font="Monospace"),
            Text("\eta=\eta/2", font="Monospace"),
        ).arrange(DOWN, aligned_edge=LEFT).scale(0.4).to_edge(DOWN, buff=0.5)
        
        # Animate line by line
        self.play(Write(pseudocode))
        #endregion
        
        # Add to scene
        self.play(Create(axes))
        self.play(Create(phi_graph), Write(phi_label))
        self.play(Create(line_graph), Write(line_label))
        
        
        
        
        alpha = 2.25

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
            self.play(Indicate(pseudocode[0][5:]),color=YELLOW_C,run_time=1)
            self.wait(2)
            # Animate both trackers together
            self.play(
                sufficient_tracker.animate.set_value(new_alpha),
                phi_tracker.animate.set_value(new_alpha),Indicate(pseudocode[1],color=YELLOW_C),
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
        
        self.wait()




class Compar(Scene):
    def construct(self):
        



    
        # User-provided parameters
        
        
        # Define the function symbolically
        x_sym = symbols('x')
        f_sym = x_sym**2 + 1          # objective function
        
        # Calculate derivatives symbolically
        f_prime_sym = diff(f_sym, x_sym)
        
        # Convert to numerical functions
        f = lambdify(x_sym, f_sym, 'numpy')
        f_prime = lambdify(x_sym, f_prime_sym, 'numpy')
        
        x_val = -2                   # starting point
        d_val = -f_prime(x_val)                  # descent direction
        beta = 0.1
        tau = 1.8


        # Define phi and its derivative
        def phi(alpha): 
            return f(x_val + alpha * d_val)
        
        def phi_grad(alpha): 
            return f_prime(x_val + alpha * d_val) * d_val
        
        # Initial values
        phi_0 = phi(0)
        phi_prime_0 = phi_grad(0)
        
        # Calculate optimal alpha (where phi'(alpha) = 0)
        # Solve symbolically: f'(x + αd)*d = 0
        alpha_sym = symbols('α')
        equation = diff(f_sym.subs(x_sym, x_val + alpha_sym * d_val), alpha_sym)
        alpha_star = float(solve(equation, alpha_sym)[0])
        
        # Create axes
        axes = Axes(
            x_range=[0, 3, 1],  # Automatically adjust x-range
            y_range=[0, 10, 1],
            x_length=6,
            y_length=5,
            axis_config={"color": GREY},
            tips=False
        ).to_edge(RIGHT).add_coordinates()
        
        axes1 = Axes(
            x_range=[-3, 3, 1],  # Automatically adjust x-range
            y_range=[0, 9, 1],
            x_length=6,
            y_length=5,
            axis_config={"color": GREY},
            tips=False
        ).to_edge(LEFT).add_coordinates()


        function_graph=axes1.plot(f,color=WHITE,x_range=[-2.5,2.5],use_smoothing=True)
        # Plot φ(α)
        phi_graph = axes.plot(phi, color=BLUE, x_range=[0, 2.5], use_smoothing=True)
        
        # Plot line: φ(0) + β φ'(0) α
        linear_approx = lambda a: phi_0 + beta * phi_prime_0 * a
        line_graph = axes.plot(linear_approx, color=RED, x_range=[0, 2.5])
        
        # Vertical lines for α*, τ
        
        tau_line = axes.get_vertical_line(
            axes.c2p(tau, phi(tau)), color=GREEN, line_func=DashedLine
        )
        
        # Labels
        phi_label = MathTex(r"\phi(\alpha)", color=BLUE).next_to(phi_graph, DOWN)
        line_label = MathTex(r"\phi(0) + \beta \phi'(0)\alpha", color=RED).next_to(line_graph, UP)
        
        
        # Add to scene
        self.play(Create(axes),Create(axes1))
        self.play(Create(phi_graph), Write(phi_label),Create(function_graph))
        self.play(Create(line_graph), Write(line_label))
        
        
        
        
        alpha = 2.25

        # Create trackers for both alpha values
        sufficient_tracker = ValueTracker(alpha)
        phi_tracker = ValueTracker(alpha)

        # Create dots (will be updated by trackers)
        sufficient_dot = Dot(color=RED_E)
        phi_dot = Dot(color=BLUE_C)


        
        # function dot
        func_point=axes1.c2p(x_val,f(x_val))
        dot_func_point=Dot(color=BLUE,point=func_point)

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
            Create(dot_func_point)
            
            
        )
        self.play(Write(sufficient_label),Write(phi_label))
                  
                  
        new_alpha=0
        # Animation loop
        while phi(phi_tracker.get_value()) > linear_approx(sufficient_tracker.get_value()):
            new_alpha = sufficient_tracker.get_value() / 2
            
            # Animate both trackers together
            self.play(
                sufficient_tracker.animate.set_value(new_alpha),
                phi_tracker.animate.set_value(new_alpha),
                run_time=1.5
            )
            
            self.wait(0.5)
        new_coordinates=x_val+new_alpha*d_val
        new_func_point=axes1.c2p(x_val+new_alpha*d_val,f(x_val+new_alpha*d_val))
        new_dot_func=Dot(color=BLUE,point=new_func_point)
        self.play(ReplacementTransform(dot_func_point,new_dot_func))
        # Clean up
        sufficient_dot.clear_updaters()
        phi_dot.clear_updaters()

        sufficient_vertical.clear_updaters()
        phi_vertical.clear_updaters()
        sufficient_horizontal.clear_updaters()
        phi_horizontal.clear_updaters()
        
        self.wait()




        self.wait(2)



class Intro(Scene):
    def construct(self):
        stochastic_ways=Text("Stochastic Ways",font="Comfortaa")
        self.play(Write(stochastic_ways))
        self.wait(1)
        self.play(Unwrite(stochastic_ways))
        
        bisection=Text("Armijo backtracking")
        self.play(Write(bisection))
        self.wait(1)
        
        self.play(bisection.animate.move_to([0,3,0]))
        self.wait(1)
        self.wait(2)

        armijo_rule=MathTex(r'f(x+\eta*d) \leq f(x)+\eta \beta grad f(x) *d',font_size=34)

        self.play(Write(armijo_rule))
        self.wait(1)

        self.play(armijo_rule.animate.next_to(bisection,DOWN*2))


        group_phi=VGroup(
            MathTex(r'\phi(\eta)=f(x+\eta*d)'),
            MathTex(r'\phi(0)=f(x+0*d)'),
            MathTex(r'\phi(0)=f(x)')

        ).scale(0.9)
        self.wait(1)
        self.play(Write(group_phi[0]))
        self.wait(0.5)
        copy_text=group_phi[0].copy()
        self.play(copy_text.animate.to_edge(LEFT))
        self.wait(0.5)
        for i in range(0,2):
            self.play(TransformMatchingShapes(group_phi[i],group_phi[i+1]))
            self.wait(1)
            if i==1:(self.play(group_phi[i+1].animate.next_to(copy_text,DOWN)))
        
        group_phi_derivative=VGroup(
            MathTex(r"\phi(\eta)=f(x+\eta*d)"),
            MathTex(r"\phi'(\eta)=gradf(x+\eta*d)^T d"),
            MathTex(r"\phi'(0)=gradf(x+0*d)^T d"),
            MathTex(r"\phi'(0)=gradf(x)^T d")

        ).scale(0.9)
        self.play(Write(group_phi_derivative[0]))
        for i in range(0,3):
            self.play(TransformMatchingShapes(group_phi_derivative[i],group_phi_derivative[i+1]))
            self.wait(1)
            if i==2:(self.play(group_phi_derivative[i+1].animate.next_to(group_phi[-1],DOWN)))
        
        self.wait(0.5)
        self.play(armijo_rule.animate.move_to([3,0,0]))
        self.wait(1)
        phi_comp=VGroup(
            copy_text,
            group_phi[2],
            group_phi_derivative[3]

        )
        new_armijo_rule=MathTex(r"phi(\eta) \leq phi(0)+\eta*\beta  phi'(0) ")
        self.play(ReplacementTransform(armijo_rule,new_armijo_rule),ReplacementTransform(phi_comp,new_armijo_rule))


        self.wait(1)
