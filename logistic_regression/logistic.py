
from tracemalloc import start
from manim import *
from manim.opengl import view_matrix
from manim.utils.color.XKCD import CYAN
import numpy as np

# config.background_color = "#0f0f1a" # Dark purple-black background
class Scene2Odds(Scene):
    def construct(self):
        wait=1
        f="monospace"
        c_group = VGroup()
        
        for i in range(10):
            c_group.add(Circle().set_style(fill_color=GREY_A,stroke_width=3,stroke_color=WHITE,sheen_factor=-0.3,sheen_direction=UR))
        

        # For example, show the group by fading it in:
        c_group.arrange_in_grid(2,5) 
        self.play(Create(c_group,run_time=4))
        self.play(c_group.animate.set_style(fill_opacity=0.5))

        self.wait(wait)

        for var, i in zip( c_group,range(10) ):
            if i<7:
                self.play(var.animate.set_style(fill_color=BLUE),run_time=0.5)
            else:
                self.play(var.animate.set_style(fill_color=RED),run_time=0.5)


        c_group1=VGroup(c_group[:7])
        c_group2=VGroup(c_group[7:])


        scale_of_balls=0.4
        dummy_group=c_group1.copy()
        dummy_group.scale(scale_of_balls).to_edge(LEFT,buff=RIGHT*1.5).shift(UP),

        line=Line(dummy_group.get_left(),dummy_group.get_right()).next_to(dummy_group,DOWN)


        self.play(AnimationGroup(c_group1.animate.scale(scale_of_balls).next_to(line,UP),
                  c_group2.animate.scale(scale_of_balls).next_to(line,DOWN),
                  Create(line),
                  lag_ratio=0.2))

        self.wait(wait)

        line_word=Line([ 6.55763889 ,-0.11132812  ,0.        ], [ 1.42013889 ,-0.11132812, 0 ] ).next_to(line,buff=RIGHT*1.2) # they all depedns on this 
        winning_text=Text("Number of Winning Outcomes",font=f).scale(0.5).next_to(line_word,UP)
        losing_text=Text("Number of Losing Outcomes",font=f).scale(0.5).next_to(line_word,DOWN)
        
        equal=Text("=").scale(1.2).next_to(line,RIGHT)


        self.play(AnimationGroup(Write(winning_text),
                  Write(losing_text),
                  Write(equal),
                  Create(line_word),lag_ratio=0.2))

        self.wait(wait)


        odd_text=Text(" The Odds of Wining is 7 to 3",font=f).scale(0.6).to_edge(DOWN)


        self.play(Write(odd_text))
        self.play(
        AnimationGroup(
            *[FadeOut(obj, shift=UP, scale=1) for obj in self.mobjects],
            lag_ratio=0.1
        )
    )




class Scene31(MovingCameraScene):
    def construct(self):
        wait = 0.1
        self.camera.frame.save_state()
        x_ran = 10 


        formula = MathTex(
            r"\text{Odds} = \frac{x}{N - x} =",
            r"\begin{cases}"
            r"< 1 & \text{Losing more likely} \\"
            r"= 1 & \text{Even odds (50/50)} \\"
            r"> 1 & \text{Winning more likely}"
            r"\end{cases}"
        )

        self.play(Write(formula))
        self.wait(wait)
        self.play(Unwrite(formula))
        self.wait(wait)


        def odds(x):
            return x / (x_ran+0.00001 - x)

        axes = Axes(
            x_range=[0, x_ran , 1],
            y_range=[0, 5, 1],       
            axis_config={"include_tip": False}
        ).add_coordinates()

        graph_odds = axes.plot(odds, x_range=[0, x_ran-0.1 ])

        N=MathTex(f"N={x_ran}").to_corner(UL,buff=RIGHT*2).shift(DOWN)
        self.play(Create(axes))
        self.play(Create(graph_odds),Write(N))
        self.wait(wait)


        x_val,y_val=5,1

        hline=DashedLine(
            start=axes.c2p(0,y_val),
            end=axes.c2p(x_val,y_val),
            dash_length=0.1,
            color=BLUE
        )

        vline=DashedLine(
            start=axes.c2p(x_val,0),
            end=axes.c2p(x_val,y_val),
            dash_length=0.1,
            color=BLUE
        )
        
        dot=Dot(point=axes.c2p(x_val,y_val),color=BLUE)
        self.play(Create(hline),Create(vline),Create(dot))


        start_losing=axes.c2p(0,0)
        end_losing=axes.c2p(0,1)
        end_winning=axes.c2p(0,5)


        line_losing=Line(start=start_losing,end=end_losing,color=RED,stroke_width=9)
        line_winning=Line(start=end_losing,end=end_winning,color=BLUE,stroke_width=9)

        self.play(Create(line_losing),run_time=2)
        self.wait(wait)
        self.play(Create(line_winning),run_time=2)
        self.wait(wait)
        self.play(*[FadeOut(obj, shift=UP) for obj in self.mobjects])


















# Detailed version
class OddsToLogOddsDetailed(Scene):
    def construct(self):
        wait = 0.8
        
        # Title
        title = Text("From Odds Space to Log-Odds Space", font_size=36, color=WHITE)
        title.to_edge(UP, buff=0.5)
        self.play(Write(title))
        self.wait(wait)
        
        # Stage 1: Odds space
        subtitle1 = Text("Odds Space: Asymmetric (0 to ∞)", font_size=28, color=GRAY)
        subtitle1.next_to(title, DOWN, buff=0.3)
        self.play(Write(subtitle1))
        
        x_axis = NumberLine(
            x_range=[0, 5, 1],
            length=8,
            include_numbers=True,
            font_size=32
        )
        x_axis.shift(DOWN * 0.5)
        
        # Add infinity symbol at the end
        infinity_symbol = MathTex(r"\infty", font_size=36).next_to(x_axis.get_right(), RIGHT, buff=0.2)
        
        # Segments with different visual emphasis
        losing_segment = Line(x_axis.n2p(0), x_axis.n2p(1), color=RED, stroke_width=10)
        winning_segment = Line(x_axis.n2p(1), x_axis.n2p(5), color=BLUE, stroke_width=10)
        
        # Annotations (moved further down)
        losing_brace = Brace(losing_segment, DOWN, buff=0.5)
        winning_brace = Brace(winning_segment, DOWN, buff=0.5)
        
        losing_label = Text("Losing", font_size=20, color=RED).next_to(losing_brace, DOWN)
        winning_label = Text("Winning", font_size=20, color=BLUE).next_to(winning_brace, DOWN)
        
        # Formula
        odds_eq = MathTex(
            r"\text{Odds} = \frac{x}{N-x}",
            font_size=32
        ).next_to(x_axis, UP, buff=0.8)
        
        # Animate Stage 1
        self.play(Create(x_axis), Write(infinity_symbol))
        self.play(Create(losing_segment), Create(winning_segment))
        self.play(
            Create(losing_brace), Create(winning_brace),
            Write(losing_label), Write(winning_label)
        )
        self.play(Write(odds_eq))
        self.wait(wait * 2)
        
        # Transition text
        transition_text = Text("Applying log transformation...", font_size=24, color=YELLOW)
        transition_text.to_edge(DOWN, buff=1)
        self.play(Write(transition_text))
        self.wait(wait)
        
        # Stage 2: Log-odds space
        new_subtitle = Text("Log-Odds Space: Symmetric (-∞ to +∞)", font_size=28, color=GRAY)
        
        new_x_axis = NumberLine(
            x_range=[-4, 4, 1],
            length=8,
            include_numbers=True,
            font_size=32
        )
        new_x_axis.shift(DOWN * 0.5)
        
        # New infinity symbols (created separately to avoid Group issues)
        neg_infinity = MathTex(r"-\infty", font_size=32).next_to(new_x_axis.get_left(), LEFT, buff=0.2)
        pos_infinity = MathTex(r"+\infty", font_size=32).next_to(new_x_axis.get_right(), RIGHT, buff=0.2)
        
        # New symmetric segments
        new_losing_segment = Line(new_x_axis.n2p(-4), new_x_axis.n2p(0), color=RED, stroke_width=10)
        new_winning_segment = Line(new_x_axis.n2p(0), new_x_axis.n2p(4), color=BLUE, stroke_width=10)
        
        # New braces (moved further down)
        new_losing_brace = Brace(new_losing_segment, DOWN, buff=0.5)
        new_winning_brace = Brace(new_winning_segment, DOWN, buff=0.5)
        
        # Updated labels
        new_losing_label = Text("Losing", font_size=20, color=RED).next_to(new_losing_brace, DOWN)
        new_winning_label = Text("Winning", font_size=20, color=BLUE).next_to(new_winning_brace, DOWN)
        
        # New formula
        logodds_eq = MathTex(
            r"\text{Log-Odds} = \log\left(\frac{x}{N-x}\right)",
            font_size=32
        ).next_to(new_x_axis, UP, buff=0.8)
        
        # Transform everything smoothly (handle infinity symbols separately)
        self.play(
            Transform(subtitle1, new_subtitle),
            Transform(x_axis, new_x_axis),
            Transform(losing_segment, new_losing_segment),
            Transform(winning_segment, new_winning_segment),
            Transform(losing_brace, new_losing_brace),
            Transform(winning_brace, new_winning_brace),
            Transform(losing_label, new_losing_label),
            Transform(winning_label, new_winning_label),
            TransformMatchingTex(odds_eq, logodds_eq),
            Transform(transition_text, Text("Transformation complete!", font_size=24, color=GREEN).to_edge(DOWN, buff=1)),
            run_time=4
        )
        
        # Handle infinity symbols separately to avoid Group transformation issues
        self.play(
            FadeOut(infinity_symbol),
            FadeIn(neg_infinity),
            FadeIn(pos_infinity),
            run_time=1
        )
        
        self.wait(wait * 3)

        self.play(*[FadeOut(obj, shift=RIGHT, scale=0.9) for obj in self.mobjects])











class Oddtoproba(Scene):
    def construct(self):
        wait = 0.1
        
        equation_proba_win = MathTex(
            r"P(\text{win}) = \frac{\text{Winning}}{\text{all possible outcomes}}"
        ).scale(0.5)
        equation_proba_lose = MathTex(
            r"P(\text{lose}) = \frac{\text{Losing}}{\text{all possible outcomes}}"
        ).scale(0.5)
        self.play(Write(equation_proba_win))
        self.wait(wait)
        self.play(equation_proba_win.animate.to_edge(LEFT))
        self.play(Write(equation_proba_lose))
        self.wait(wait)
        self.play(equation_proba_lose.animate.to_edge(RIGHT))
        self.wait(wait)


        g1=VGroup(equation_proba_lose,equation_proba_win)
        eq1 = MathTex(
            r"\frac{P(\text{win})}{P(\text{lose})} = ",
            r"\frac{\frac{\text{Winning}}{\text{all possible outcomes}}}{\frac{\text{Losing}}{\text{all possible outcomes}}}"
        )
        self.play(TransformMatchingTex(g1,eq1,transform_mismatches=True))
        self.wait(wait)


        eq2 = MathTex(
            r"\frac{P(\text{win})}{P(\text{lose})} = ",
            r"\frac{\text{Winning}}{\text{Losing}}"
        )

        eq3 = MathTex(
            r"\frac{P(\text{win})}{P(\text{lose})} = \frac{\text{Winning}}{\text{Losing}}=\text{odds} "
        )

        eq4 = MathTex(
            r"\text{odds} = \frac{P(\text{win})}{P(\text{lose})} "
        )

        # Keep identical substrings exactly the same for matching
        self.play(TransformMatchingTex(eq1, eq2, transform_mismatches=True))
        self.wait(wait)
        self.play(TransformMatchingTex(eq2, eq3, transform_mismatches=True))
        self.wait(wait)
        self.play(TransformMatchingTex(eq3,eq4,transform_mismatches=True))
        self.wait(wait)

        since_binary = MathTex(
            r"\text{Since we have a binary possibility (either 1 or 0, win or lose), }",
            r"P(\text{lose}) = 1 - P, (P=P(win))"
        ).set_color_by_gradient(PINK, PURPLE,BLUE_E).scale(0.6).to_corner(DOWN)

        self.play(Write(since_binary))
        self.wait(wait)
        # Alternative version with more detail
        eq5= MathTex(
            r"\text{logit}(p) = \log\left(\frac{p}{1-p}\right) \text{ where } \begin{cases} "
            r"\text{logit}(p) > 0 & \text{if } p > 0.5 \\ "
            r"\text{logit}(p) = 0 & \text{if } p = 0.5 \\ "
            r"\text{logit}(p) < 0 & \text{if } p < 0.5 "
            r"\end{cases}"
        )
        

        self.play(TransformMatchingTex(eq4,eq5,transform_mismatches=True))


        rec1 = SurroundingRectangle(eq5, stroke_width=7, buff=0.2)
        rec1.set_stroke(color=PURPLE, width=7)  # optional base stroke
        rec1.set_color_by_gradient(PINK, PURPLE)
        self.play(Create(rec1))
        self.wait(wait)

        text = Text("Logit pre-activation",font='monospace').to_corner(UP)
        text.set_color_by_gradient(  PURPLE_C ,PURPLE_E)
        self.play(Write(text))
        self.wait(wait)
        
        # self.play(*[FadeOut(obj, shift=UP, scale=0.9) for obj in self.mobjects])





                





class Scene3(Scene):
    def construct(self):
        wait=0.1
        title = Text("In logistic regression, the logit is simply the raw linear score:", 
                    font_size=20, color=WHITE).to_edge(UP, buff=1)
        
        # Main equation
        equation = MathTex(
            r"\text{logit}(p) = w^\top x + b",
            font_size=48
        ).center()
        
        # Animation sequence
        self.play(Write(title))
        self.wait(wait)
        
        self.play(Write(equation))
        self.wait(wait)
        self.play(AnimationGroup(Unwrite(title),Unwrite(equation),lag_ratio=0.34))
        
        # Add explanation about true labels
        true_label_text = Text(
            "In case of true labels in training data:",
            font_size=24, color=WHITE
        ).to_edge(UP, buff=0.5)
        
        winning_text = MathTex(r"p = 1 \text{ for winning}", color=BLUE, font_size=24)
        losing_text = MathTex(r"p = 0 \text{ for losing}", color=RED, font_size=24)
        
        label_group = VGroup(winning_text, losing_text).arrange(DOWN, buff=0.3).next_to(true_label_text, DOWN, buff=0.3)
        
        self.play(Write(true_label_text))
        self.wait(wait)
        self.play(Write(winning_text))
        self.wait(wait)
        self.play(Write(losing_text))
        self.wait(wait)
        
        # Add logit behavior explanation
        logit_behavior_text = Text(
            "The logit function goes to:",
            font_size=24, color=WHITE
        ).next_to(label_group, DOWN, buff=0.5)
        
        infinity_winning = MathTex(r"+\infty \text{ if winning}", color=BLUE, font_size=24)
        infinity_losing = MathTex(r"-\infty \text{ if losing}", color=RED, font_size=24)
        
        infinity_group = VGroup(infinity_winning, infinity_losing).arrange(DOWN, buff=0.3).next_to(logit_behavior_text, DOWN, buff=0.3)
        
        self.play(Write(logit_behavior_text))
        self.wait(wait)
        self.play(Write(infinity_winning))
        self.wait(wait)
        self.play(Write(infinity_losing))
        self.wait(wait*5)
        
        # Clear all explanatory text
        self.play(FadeOut(VGroup(true_label_text, label_group, logit_behavior_text, infinity_group)))
        
        axes = Axes(
            x_range=[-10, 10], 
            y_range=[-10, 10],
            tips=False,  # removes the arrow tips
            axis_config={
                "include_numbers": False,  # removes coordinate labels
                "include_ticks": False     # removes tick marks too
            }
        )
        logit=lambda x:x
        linear_classi=axes.plot(logit,color=YELLOW_C)
        self.play(AnimationGroup(Create(axes),Create(linear_classi),lag_ratio=0.2)) 
        arrow_up = Arrow(
            axes.coords_to_point(0, 7),
            axes.coords_to_point(0, 11),
            color=BLUE,
            stroke_width=10
        ).set_stroke(width=7)
        arrow_down = Arrow(
            axes.coords_to_point(0, -7),
            axes.coords_to_point(0, -11),
            color=RED,
            stroke_width=10
        ).set_stroke(width=7)
        
        infinity_up = MathTex(r"+\infty", color=BLUE).next_to(arrow_up, RIGHT, buff=0.2)
        infinity_down = MathTex(r"-\infty", color=RED).next_to(arrow_down, RIGHT, buff=0.2)
        
        self.play(
            GrowArrow(arrow_up),
            GrowArrow(arrow_down),
            Write(infinity_up),
            Write(infinity_down)
        )
        self.wait(wait)
        
        first_group=VGroup(arrow_down,arrow_up,infinity_down,infinity_up,linear_classi,axes)
        group_winning_balls=VGroup()
        group_losing_balls=VGroup()
        for i in range(10):
            ball_scale=0.2
            if i<5:
                random_x_win=np.random.random()*3+7
                ball=Circle().set_style(
                    fill_opacity=1,
                    stroke_color=BLUE,
                    fill_color=BLUE_C,
                    sheen_factor=-0.3,
                    sheen_direction=UR
                ).scale(ball_scale)
                ball.move_to(axes.c2p(random_x_win,12))
                group_winning_balls.add(ball)
                self.play(FadeIn(ball), run_time=0.2)
                
            else:
                random_x_lose=-np.random.random()*3-7
                ball=Circle().set_style(
                    fill_opacity=1,
                    stroke_color=RED,
                    fill_color=RED_C,
                    sheen_factor=-0.3,
                    sheen_direction=UR
                ).scale(ball_scale)
                ball.move_to(axes.c2p(random_x_lose,-12))
                group_losing_balls.add(ball)
                self.play(FadeIn(ball), run_time=0.2)
        
        self.wait(wait*5)
        
        # Transform to sigmoid function with new axes
        # Fade out old elements
        
        # Create new axes for sigmoid with proper range [0,1]
        sigmoid_axes = Axes(
            x_range=[-10, 10, 5], 
            y_range=[0, 1, 0.5],
            tips=True,
            axis_config={
                "include_numbers": True,
                "font_size": 20
            },
            x_length=8,
            y_length=5
        )
        
        # Add axis labels
        x_label = sigmoid_axes.get_x_axis_label("x", edge=DOWN, direction=DOWN, buff=0.4)
        y_label = sigmoid_axes.get_y_axis_label("p", edge=LEFT, direction=LEFT, buff=0.4)
        
        # Create sigmoid function (actual sigmoid, not scaled)
        sigmoid = lambda x: 1 / (1 + np.exp(-x))
        sigmoid_curve = sigmoid_axes.plot(sigmoid, color=PURPLE_C, x_range=[-10, 10])
        
        # Add transformation text
        transform_text = Text("Transform to Sigmoid Function", font_size=24).set_color_by_gradient(PINK,PURPLE).to_corner(UL)
        sigmoid_equation = MathTex(r"\sigma(x) = \frac{1}{1 + e^{-x}}", color=GREEN, font_size=36).set_color_by_gradient(PINK,PURPLE).next_to(transform_text, DOWN)
        
        self.wait(wait)
        
        sigmoid_group=VGroup(sigmoid_axes,sigmoid_curve,sigmoid_equation,transform_text,x_label,y_label)
        # Move balls to new sigmoid positions


        winning_ball_transforms = []
        losing_ball_transforms = []
        
        for ball in group_winning_balls:
            # Map winning balls to positive x values on sigmoid
            x_coord = np.random.random() * 3 + 7  # Random x between 2 and 5
            new_y = sigmoid(x_coord)
            new_pos = sigmoid_axes.c2p(x_coord, new_y)
            winning_ball_transforms.append(ball.animate.move_to(new_pos))
        
        for ball in group_losing_balls:
            # Map losing balls to negative x values on sigmoid
            x_coord = -np.random.random() * 3 - 7  # Random x between -5 and -2
            new_y = sigmoid(x_coord)
            new_pos = sigmoid_axes.c2p(x_coord, new_y)
            losing_ball_transforms.append(ball.animate.move_to(new_pos))
        
# Move balls to sigmoid curve at the same time
        self.play(
        ReplacementTransform(first_group, sigmoid_group),
        *winning_ball_transforms,
        *losing_ball_transforms,
        run_time=2
    )
        self.wait(wait*10)
        self.play(*[FadeOut(obj, shift=LEFT, ) for obj in self.mobjects])
        

class Scene5(Scene):
    def construct(self):

        wait=0.1
        sigmoid=lambda x,w:1/(1+np.exp(-x*w))

        axes=Axes(
            x_range=[-3,3,1],
            y_range=[0,1,1],

        )
        w=ValueTracker(1)
        sigmoid_graph=always_redraw(lambda:axes.plot(lambda x:sigmoid(x,w.get_value())))


        text_number=MathTex("||W|=").to_corner(UL)
        number=DecimalNumber(1).next_to(text_number,RIGHT)
        number.add_updater(lambda m: m.set_value(w.get_value()))

        self.play(
            AnimationGroup(
                Create(axes),
                Create(sigmoid_graph),
                Write(text_number),
                Write(number),
                lag_ratio=0.2
            )
        )
        self.play(w.animate.set_value(20),run_time=4)
        self.wait(wait)
        self.play(w.animate.set_value(1),run_time=4)
        self.wait(wait)

class Scene6(Scene):
    def construct(self):
        wait=0.1

        MLE = Text("Maximum Likelihood Estimation",font="monospace")
        self.play(Write(MLE))
        self.wait(wait)

        self.play(MLE.animate.scale(0.5).to_edge(UP))
        self.wait()

        mle_equation=MathTex("\text{MLE} = P(D \mid W) = \prod P(y_i \mid x_i, W)")



from manim import *



class CompactMLEFlow(Scene):
    def construct(self):
        """Even more compact version - single flow"""
        waitt = 0.6
        
        # Gradient colors
        colors = ["#FF6B9D", "#C44693", "#8E44AD", "#6C5CE7", "#A855F7"]
        
        # Title
        title = Text("MLE to Cross-Entropy", font_size=28).set_color_by_gradient(*colors[:3])
        title.to_edge(UP, buff=0.3)
        self.play(Write(title))
        
        # All equations in a vertical flow (compact)
        eq1 = MathTex(r"P(D|W) = \prod P(y_i|x_i,W)", font_size=32)
        eq1.move_to(UP * 2)
        
        eq2 = MathTex(r"\log P(D|W) = \sum \log P(y_i|x_i,W)", font_size=32)
        eq2.move_to(UP * 0.8)
        
        eq3 = MathTex(r"-\sum \log P(y_i|x_i,W)", font_size=32)
        eq3.move_to(DOWN * 0.4)
        
        eq4 = MathTex(r"\text{NLL} = -\frac{1}{N}\sum \log P(y_i|x_i,W)", font_size=32)
        eq4.move_to(DOWN * 1.6)
        
        final = MathTex(r"\text{Binary Cross-Entropy Loss}", font_size=36)
        final.set_color_by_gradient(*colors)
        final.move_to(DOWN * 2.8)
        
        # Arrows between equations
        arrows = []
        labels = ["log", "negate", "average", "="]
        arrow_colors = colors[1:5]
        
        positions = [
            (eq1.get_bottom(), eq2.get_top()),
            (eq2.get_bottom(), eq3.get_top()),
            (eq3.get_bottom(), eq4.get_top()),
            (eq4.get_bottom(), final.get_top())
        ]
        
        # Animate step by step
        self.play(Write(eq1))
        self.wait(waitt)
        
        for i, ((start, end), label, color) in enumerate(zip(positions, labels, arrow_colors)):
            arrow = Arrow(start + DOWN * 0.1, end + UP * 0.1, color=color, buff=0.1)
            label_text = Text(label, font_size=20, color=color).next_to(arrow, RIGHT, buff=0.2)
            
            arrows.append(VGroup(arrow, label_text))
            
            self.play(GrowArrow(arrow), Write(label_text))
            
            if i == 0:
                self.play(Write(eq2))
                # Highlight transformation
                highlight = SurroundingRectangle(eq1[0][7], color=colors[0])  # ∏
                highlight2 = SurroundingRectangle(eq2[0][10], color=colors[2])  # ∑
                self.play(Create(highlight))
                self.play(Transform(highlight, highlight2))
                self.play(FadeOut(highlight))
                self.wait(waitt)
                
            elif i == 1:
                self.play(Write(eq3))
                # Highlight negative
                neg_highlight = SurroundingRectangle(eq3[0][0], color=colors[0])
                self.play(Create(neg_highlight))
                self.play(FadeOut(neg_highlight))
                self.wait(waitt)
                
            elif i == 2:
                self.play(Write(eq4))
                # Highlight 1/N
                avg_highlight = SurroundingRectangle(eq4[0][7:11], color=colors[1])
                self.play(Create(avg_highlight))
                self.play(FadeOut(avg_highlight))
                self.wait(waitt)
                
            elif i == 3:
                self.play(Write(final))
                self.wait(waitt)
                
        
        # Final emphasis
        final_box = SurroundingRectangle(final, color=colors[0], buff=0.3)
        self.play(Create(final_box))
        
        self.wait(waitt * 2)



from manim import *
class GradientDescentLogistic(Scene):
    def construct(self):
        wait = 0.8
        
        # Gradient colors (only for title and final equation)
        colors = ["#FF6B9D", "#C44693", "#8E44AD", "#6C5CE7", "#A855F7"]
        
        # Title (keep colors)
        title = Text("Gradient Descent for Logistic Regression",font="monospace", font_size=28)#.set_color(PURPLE_C)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title))
        
        # Start with our NLL loss (no colors)
        loss_eq = MathTex(
            r"\mathcal{L} = -\frac{1}{N}\sum_{i=1}^N [y_i \log(\sigma(w^T x_i)) + (1-y_i) \log(1-\sigma(w^T x_i))]",
            font_size=28
        )
        loss_eq.move_to(UP * 2.2)
        
        self.play(Write(loss_eq))
        self.wait(wait)
        
        # Sigmoid function reminder (no colors)
        sigmoid_eq = MathTex(
            r"\sigma(z) = \frac{1}{1 + e^{-z}}, \quad z = w^T x_i",
            font_size=24
        )
        sigmoid_eq.next_to(loss_eq, DOWN, buff=0.3)
        
        self.play(Write(sigmoid_eq))
        self.wait(wait)
        
        # Fade out and shift up the first two equations
        self.play(
            FadeOut(loss_eq, shift=UP),
            FadeOut(sigmoid_eq, shift=UP)
        )
        self.wait(wait)
        
        # Taking the gradient (no colors)
        
        # Chain rule application (step by step) (no colors)
        chain_rule = MathTex(
            r"\frac{\partial \mathcal{L}}{\partial w} = -\frac{1}{N}\sum_{i=1}^N \frac{\partial}{\partial w}[y_i \log(\sigma_i) + (1-y_i) \log(1-\sigma_i)]",
            font_size=26
        )
        chain_rule.move_to(UP )
        
        self.play(Write(chain_rule))
        self.wait(wait)
        
        # Apply chain rule to each term (no colors)
        chain_detail = MathTex(
            r"= -\frac{1}{N}\sum_{i=1}^N \left[y_i \frac{1}{\sigma_i} \frac{\partial \sigma_i}{\partial w} + (1-y_i) \frac{-1}{1-\sigma_i} \frac{\partial \sigma_i}{\partial w}\right]",
            font_size=24
        )
        chain_detail.next_to(chain_rule,DOWN)
        
        self.play(Write(chain_detail))
        self.wait(wait)
        
        # Key insight: derivative of sigmoid (no colors)
        sigmoid_derivative = MathTex(
            r"\frac{\partial \sigma_i}{\partial w} = \sigma_i(1-\sigma_i) x_i",
            font_size=26
        )
        sigmoid_derivative.next_to(chain_detail,DOWN)
        
        # Highlight box around this key result (no colors)
        
        self.play(Write(sigmoid_derivative))
        self.wait(wait)
        
        # Substitute and simplify (no colors)
        substitute = MathTex(
            r"= -\frac{1}{N}\sum_{i=1}^N \left[y_i(1-\sigma_i) - (1-y_i)\sigma_i\right] x_i",
            font_size=26
        )
        substitute.next_to(sigmoid_derivative,DOWN)
        
        self.play(Write(substitute))
        self.wait(wait)
        
        # Final simplified gradient (keep colors)
        final_gradient = MathTex(
            r"\frac{\partial \mathcal{L}}{\partial w} = \frac{1}{N}\sum_{i=1}^N (\sigma_i - y_i) x_i",
            font_size=30
        ).set_color_by_gradient(PURPLE_C,PURPLE,BLACK)
        final_gradient.next_to(substitute,DOWN)
        
        # Highlight the final result (keep colors)
        
        self.play(Write(final_gradient))
        self.wait(wait * 2)
        # Clear everything except the gradient and title
        self.play(
            FadeOut(chain_rule),
            FadeOut(chain_detail),
            FadeOut(sigmoid_derivative),
            FadeOut(substitute),
        )
        
        # Move gradient to top
        self.play(final_gradient.animate.move_to(UP * 1.5))
        
        self.wait(wait)


  

class Scene8(Scene):
    def construct(self):

        wait=0.1
        softmax_equation = MathTex(
            r"\mathrm{Softmax}(a_i) = \frac{e^{a_i}}{\sum_{j=1}^{K} e^{a_j}}, \quad",
            r"\text{where } a_i = X \cdot W_c"
        ).scale(0.5)

        self.play(Write( softmax_equation ))
        self.wait(wait)

        self.play(Unwrite(softmax_equation))

        x=np.array([[ 2,2,1 ]])
        w=np.array([ 
            [-0.3,0.6,0.23],
            [-0.7,0.37,0.3],
            [1.6,0.3,0.64],

        ])

        w_matrix=Matrix(w).scale(0.6)

        cdot=MathTex(r"\cdot").next_to(w_matrix,LEFT)
        x_matrix=Matrix(x).scale(0.6).next_to(cdot,LEFT)

        w_symbols=Matrix([
            [r"w_{22}",r"w_{22}",r"w_{23}"],
            [r"w_{11}",r"w_{12}",r"w_{13}"],
            [r"b_{01}",r"b_{02}",r"b_{03}"],
        ]).scale(0.7)

        w_values_matrix=Matrix(w)
        
        explanation = MathTex(
            r"w_{jc} \quad j: \text{ feature index}, \quad c: \text{ class index}"
        ).scale(0.5).next_to(w_symbols, DOWN)

        x_text=MathTex(r'X').scale(0.5).next_to(x_matrix,UP)
        w_text=MathTex(r'W').scale(0.5).next_to(w_matrix,UP)



        symbol_group=VGroup(explanation,w_symbols)
        self.play(Write(w_symbols))
        self.play(Write(explanation))

        self.wait(wait)

        self.play(ReplacementTransform(symbol_group,w_matrix),Write(w_text))
        self.wait(wait)
        self.play(Write(x_matrix),Write(cdot),Write(x_text))

        equal=MathTex(r"=").next_to(w_matrix,RIGHT)

        mutiplicaiton=VGroup(w_matrix.copy(),x_matrix.copy())


        a=np.round(x@w,2)
        a_matrix=Matrix(a).scale(0.6).next_to(equal,RIGHT)


        self.wait(wait)
        self.play(AnimationGroup(
            Write(equal),
            ReplacementTransform(mutiplicaiton,a_matrix),
            lag_ratio=0.4
        ))
        self.wait(wait)

        all=VGroup(x_text,x_matrix,w_matrix,w_text,cdot,equal)

        ai_text=MathTex(r"a_i=").scale(0.6).shift(LEFT*1.7 ).to_edge(LEFT,buff=1)
        self.play(FadeOut(all,shift=LEFT),a_matrix.animate.move_to([0,0,0]).to_edge(LEFT,buff=1.75),Write(ai_text))

        a_group=VGroup(
            a_matrix,
            ai_text
        )



        self.wait(wait)

        labels=["class 1","class 2",'class 3']
        chart_a=BarChart(

            a.flatten(),
            bar_names=labels,
            y_range=[-10,10,5],
            x_length=7,
            y_length=7,
            x_axis_config={"font_size":36}
        ).scale(1).to_corner(RIGHT)
        c_bar_a=chart_a.get_bar_labels(font_size=26)
        self.play(Create(chart_a),Write(c_bar_a))

        exp_a=np.round(np.exp(a),2)

        exp_a_text=MathTex(r"\exp(a_i) =").scale(0.6).move_to(ai_text)
        
        exp_a_matrix=Matrix(exp_a).scale(0.6).next_to(exp_a_text,RIGHT)
        


        exp_a_group=VGroup(
            exp_a_matrix,
            exp_a_text
        )
        


        self.play(ReplacementTransform(a_group,exp_a_group))

        self.play(chart_a.animate.change_bar_values(exp_a.flatten(),update_colors=True))

        c_bar_a2=chart_a.get_bar_labels(font_size=26)
        self.play(Unwrite(c_bar_a),Write(c_bar_a2))
        self.wait(wait)

        def softmax(x):
            """Compute softmax with numerical stability"""
            x_max = np.max(x, axis=-1, keepdims=True)
            e_x = np.exp(x - x_max)
            s = e_x / np.sum(e_x, axis=-1, keepdims=True)
            return np.round(s, 2)
        
        softmax_a=softmax(a)


        softmax_a_text=MathTex(r"\mathrm{Softmax}(a_i) = \frac{e^{a_i}}{\sum_{j=1}^{K} e^{a_j}}, \quad").scale(0.6).to_edge(LEFT)        
        softmax_a_matrix=Matrix(softmax_a).scale(0.6).next_to(softmax_a_text,RIGHT)

        softmax_group=VGroup(
            softmax_a_text,
            softmax_a_matrix
        )

        self.play(ReplacementTransform(exp_a_group,softmax_group))



        labels=["Probabilty 1","Probabilty 2",'Probabilty 3']
        chart_a_softmax=BarChart(
            softmax_a.flatten(),
            bar_names=labels,
            y_range=[0,1,1],
            x_length=7,
            y_length=4,
            x_axis_config={"font_size":36}
        ).scale(1).to_corner(RIGHT)

        c_bar_a_softmax=chart_a_softmax.get_bar_labels(font_size=26)

        old_bar_char=VGroup(
            chart_a,
            c_bar_a2 
        )
        new_bar_char=VGroup(
            chart_a_softmax,
            c_bar_a_softmax
        )
        self.play(ReplacementTransform(old_bar_char,new_bar_char))
        self.play(AnimationGroup(
            *[FadeOut(obj, shift=UP, scale=1) for obj in self.mobjects],
            lag_ratio=0.1
        ))





























class Scene9(Scene):
    def construct(self):
        wait = 0.1
        example_text = Text("Multinomial Logistic Regression with Gradient Descent (η=0.5)", 
                          font="monospace", font_size=16).to_corner(UL)
        self.play(Write(example_text))

        # Initial data setup
        x_matrix = Matrix([
            [10, 1],
            [10, 1],
            [0, 1],
            [0, 1],
            [-10, 1],
            [-10, 1],
        ]).scale(0.5).to_edge(LEFT)

        y_matrix = Matrix([
            [0],
            [0],
            [1],
            [1],
            [2],
            [2],
        ]).scale(0.5).next_to(x_matrix)

        one_hot_encode = Matrix([
            [1, 0, 0],
            [1, 0, 0],
            [0, 1, 0],
            [0, 1, 0],
            [0, 0, 1],
            [0, 0, 1],
        ]).scale(0.5).next_to(x_matrix)

        label_x = MathTex(r"X_1 \qquad X_0", font_size=25).next_to(x_matrix, UP)
        label_y = MathTex(r"y", font_size=25).next_to(y_matrix, UP)
        label_y_one_hot = MathTex(r"y_0 \qquad y_1 \qquad y_2", font_size=25).next_to(one_hot_encode, UP)

        W_matrix = Matrix([
            [r"w_{0}", r"w_{1}", r"w_{2}"],
            [r"b_{0}", r"b_{1}", r"b_{2}"],
        ]).scale(0.5).next_to(one_hot_encode, RIGHT)

        self.play(AnimationGroup(
            Write(x_matrix),
            Write(label_x),
            Write(y_matrix),
            Write(label_y),
            lag_ratio=0.2
        ))

        self.wait(wait)

        self.play(AnimationGroup(
            ReplacementTransform(y_matrix, one_hot_encode),
            ReplacementTransform(label_y, label_y_one_hot),
            lag_ratio=0.2
        ))
        self.wait(wait)

        self.play(Write(W_matrix))
        self.wait(wait)

        # Initial weights
        W_matrix_values = Matrix([
            [0.7, 0, -0.7],
            [-1, 2, -1],
        ]).scale(0.5).next_to(one_hot_encode, RIGHT)

        W_label = MathTex(r"W^{(0)}", font_size=25).next_to(W_matrix_values, UP)

        self.play(AnimationGroup(
            ReplacementTransform(W_matrix, W_matrix_values),
            Write(W_label)
        ))

        # Create bullet notes on the right side of the screen
        bullet_group = VGroup()

        # Bullet points
        bullet1 = Text("•", font_size=24, color=WHITE)
        logit_text = MathTex(r"\text{logit} = a = X \cdot W", font_size=28)
        logit_line = VGroup(bullet1, logit_text).arrange(RIGHT, buff=0.2)

        bullet2 = Text("•", font_size=24, color=WHITE)
        sigmoid_text = MathTex(r"U = \text{softmax}(a)", font_size=28)
        sigmoid_line = VGroup(bullet2, sigmoid_text).arrange(RIGHT, buff=0.2)

        bullet3 = Text("•", font_size=24, color=WHITE)
        grad_text = MathTex(r"\nabla \mathcal{L} = X^T \cdot (U - y)", font_size=28)
        grad_line = VGroup(bullet3, grad_text).arrange(RIGHT, buff=0.2)

        bullet4 = Text("•", font_size=24, color=WHITE)
        update_text = MathTex(r"W^{(t+1)} = W^{(t)} - \eta \nabla \mathcal{L}", font_size=28, color=WHITE)
        update_line = VGroup(bullet4, update_text).arrange(RIGHT, buff=0.2)

        # Arrange all bullet points vertically
        bullet_group = VGroup(logit_line, sigmoid_line, grad_line, update_line).arrange(
            DOWN, buff=0.3, aligned_edge=LEFT)

        # Position on the right side of the screen
        bullet_group.to_edge(RIGHT, buff=1).shift(UP * 2.5)

        # Animate writing each bullet point
        self.play(Write(logit_line))
        self.wait(wait)
        self.play(Write(sigmoid_line))
        self.wait(wait)
        self.play(Write(grad_line))
        self.wait(wait)
        self.play(Write(update_line))
        self.wait(wait)

        # Data arrays
        x = np.array([
            [10, 1],
            [10, 1],
            [0, 1],
            [0, 1],
            [-10, 1],
            [-10, 1],
        ])

        ohe = np.array([
            [1, 0, 0],
            [1, 0, 0],
            [0, 1, 0],
            [0, 1, 0],
            [0, 0, 1],
            [0, 0, 1],
        ])

        # Initial weights
        W = np.array([
            [0.7, 0, -0.7],
            [-1, 2, -1],
        ])

        eta = 0.01

        def softmax(x):
            """Compute softmax with numerical stability"""
            x_max = np.max(x, axis=-1, keepdims=True)
            e_x = np.exp(x - x_max)
            s = e_x / np.sum(e_x, axis=-1, keepdims=True)
            return np.round(s, 2)

        def compute_loss(U, y_true):
            """Compute cross-entropy loss"""
            epsilon = 1e-15
            U_clipped = np.clip(U, epsilon, 1 - epsilon)
            loss = -np.sum(y_true * np.log(U_clipped))
            return round(loss, 2)

        # Create loss display
        loss_text = MathTex(r"\text{Loss} = ", font_size=28).to_corner(UR).shift(DOWN * 2 + LEFT * 1.5)
        loss_value = MathTex(r"0.00", font_size=28, color=RED).next_to(loss_text, RIGHT)
        loss_group = VGroup(loss_text, loss_value)

        self.play(Write(loss_group))

        # Create matrices for computations (positioned lower)
        computation_group = VGroup()
        
        # Forward pass and gradient descent iterations
        iter=2
        for iteration in range(iter):  # Show 4 iterations

            # Forward pass
            a = x @ W
            U = softmax(a)
            loss = compute_loss(U, ohe)

            # Update loss display
            new_loss_value = MathTex(str(loss), font_size=28, color=RED).next_to(loss_text, RIGHT)
            self.play(ReplacementTransform(loss_value, new_loss_value))
            loss_value = new_loss_value

            # Show computation steps - positioned next to weight matrix
            # First computation (a = X @ W)
            a_text = MathTex(r"a = ", font_size=24).next_to(W_matrix_values, RIGHT, buff=1)
            a_matrix = Matrix(np.round(a, 2)).scale(0.4).next_to(a_text, RIGHT, buff=0.1)
            a_group = VGroup(a_text, a_matrix)
            
            if iteration == 0:
                self.play(AnimationGroup(
                    Indicate(bullet_group[0]),
                    Write(a_group),
                    run_time=1.5,
                    lag_ratio=0.2
                ))
            else:
                self.play(AnimationGroup(
                    Indicate(bullet_group[0]),
                    ReplacementTransform(computation_group, a_group),
                    run_time=1.5,
                    lag_ratio=0.2
                ))
            self.wait(wait)

            # Second computation (U = softmax(a))
            U_text = MathTex(r"U = ", font_size=24).next_to(W_matrix_values, RIGHT, buff=1)
            U_matrix = Matrix(U).scale(0.4).next_to(U_text, RIGHT, buff=0.1)
            if iteration==iter-1:
                U_matrix = Matrix([
                    [1,0,0],
                    [1,0,0],
                    [0,1,0],
                    [0,1,0],
                    [0,0,1],
                    [0,0,1],

                ]).scale(0.4).next_to(U_text, RIGHT, buff=0.1)
            else:
                U_matrix = Matrix(U).scale(0.4).next_to(U_text, RIGHT, buff=0.1)

            U_group = VGroup(U_text, U_matrix)

            self.play(AnimationGroup(
                Indicate(bullet_group[1]),
                ReplacementTransform(a_group, U_group),
                run_time=1.5,
                lag_ratio=0.2
            ))
            self.wait(wait)

            if iteration==iter-1:
                return
            # Compute gradient
            gradient = np.round(x.T @ (U - ohe), 2)
            
            # Third computation (gradient)
            grad_comp_text = MathTex(r"\nabla \mathcal{L} = ", font_size=24).next_to(W_matrix_values, RIGHT, buff=1)
            grad_matrix = Matrix(gradient).scale(0.4).next_to(grad_comp_text, RIGHT, buff=0.1)
            grad_group = VGroup(grad_comp_text, grad_matrix)

            self.play(AnimationGroup(
                Indicate(bullet_group[2]),
                ReplacementTransform(U_group, grad_group),
                run_time=1.5,
                lag_ratio=0.2
            ))
            self.wait(wait)

            # Update weights
            W_new = W - eta * gradient
            W_new = np.round(W_new, 2)

            # Fourth computation (weight update)
            update_text = MathTex(f"W^{{({iteration+1})}} = ", font_size=24).next_to(W_matrix_values, RIGHT, buff=1)
            new_W_matrix = Matrix(W_new).scale(0.4).next_to(update_text, RIGHT, buff=0.1)
            update_group = VGroup(update_text, new_W_matrix)

            self.play(AnimationGroup(
                Indicate(bullet_group[3]),
                ReplacementTransform(grad_group, update_group),
                run_time=2,
                lag_ratio=0.2
            ))
            self.wait(wait)

            # Update the main weight matrix in place
            new_W_matrix_main = Matrix(W_new).scale(0.5).move_to(W_matrix_values.get_center())
            new_W_label = MathTex(f"W^{{({iteration+1})}}", font_size=25).next_to(new_W_matrix_main, UP)

            self.play(AnimationGroup(
                ReplacementTransform(W_matrix_values, new_W_matrix_main),
                ReplacementTransform(W_label, new_W_label),
                run_time=1.5
            ))

            W_matrix_values = new_W_matrix_main
            W_label = new_W_label
            W = W_new  # Update for next iteration

            # Store current computation group for next iteration's replacement transform
            computation_group = update_group
            
            self.wait(wait * 2)

class Scene10(Scene):
    def construct(self):

        wait=0.2

        y=np.array([
            [0],
            [1],
            [2]
        ])


        y_encoded=np.array([
            [1,0,0],
            [0,1,0],
            [0,0,1],
        ])

        y_matrix=Matrix(y).scale(0.6)
        y_text=MathTex(r"y").scale(0.6).next_to(y_matrix,UP)
        y_group=VGroup(y_matrix,y_text)


        y_encoded_matrix=Matrix(y_encoded).scale(0.6)
        y_text_encoded=MathTex(r"y_0 \qquad y_1 \qquad y_2").scale(0.6).next_to(y_encoded_matrix,UP)
        y_group_encoded=VGroup(y_encoded_matrix,y_text_encoded)


        self.play(Write(y_matrix),Write(y_text))


        self.wait(wait)
        self.play(y_group.animate.shift(LEFT*2.5))
        self.wait(wait)

        arrow=Arrow(start=y_matrix.get_right(),
                    end=y_encoded_matrix.get_left(),
                    buff=0.2,
                    color=RED
                    )
        self.play(Write(y_encoded_matrix),
                  Create(arrow),
                  Write(y_text_encoded))


        self.wait(wait)

        self.play(AnimationGroup(
            Uncreate(arrow),
            Unwrite(y_group),
            y_group_encoded.animate.to_corner(LEFT),
            lag_ratio=0.3
        ))

        self.wait(wait)


        equation_one_hot = MathTex(
            r"y_0 + y_1 + y_2 = 1, \quad y_k \in \{0,1\}"
        ).scale(0.6)

        self.play(Write(equation_one_hot))
        self.wait(wait)

        third_row=y_encoded_matrix.get_rows()[2][:2]
        third_row_rec=SurroundingRectangle(third_row,color=BLUE,buff=0.1)

        self.play(Create(third_row_rec))
        self.wait(wait)

        equation_one_hot_sub = MathTex(
            r"0 + 0 + y_2 = 1, \quad y_k \in \{0,1\}"
        ).scale(0.6).move_to(equation_one_hot)
        self.play(TransformMatchingTex(equation_one_hot,equation_one_hot_sub,transform_mismatches=True))
        
        self.wait(wait)

        equation_one_hot_sub2 = MathTex(
            r" y_2 = 1, \quad y_k \in \{0,1\}"
        ).scale(0.6).move_to(equation_one_hot)
        self.play(TransformMatchingTex(equation_one_hot_sub,equation_one_hot_sub2,transform_mismatches=True))
        




        self.wait(wait)

        self.play(Uncreate(third_row_rec),equation_one_hot_sub2.animate.to_edge(UP))

        self.wait(wait)

        c_text=MathTex(r"C= \text{number of class}").scale(0.5)
        c_text2=Text(r"We need only C-1 independent pieces  information to know the category",font="monospace").scale(0.3).shift(RIGHT)
        c_text2.set_color_by_gradient(PINK,PURPLE)


        self.play(FadeIn(c_text,shift=UP))
        self.wait(wait)


        self.play(FadeIn(c_text2,shift=UP*0.7),c_text.animate.shift(UP*0.7))
        self.wait(wait)


        problem_text=Text("Identifiability Problem",font="monospace").set_color_by_gradient(BLUE_C,PURPLE_C)

        self.wait(wait)
        self.play(
            *[FadeOut(obj, shift=UP*2) for obj in self.mobjects],
            FadeIn(problem_text,shift=UP*2)
        )

        self.wait(wait)
        self.play(Unwrite(problem_text))
        self.wait(wait)








class Scene12(Scene):
    def construct(self):
        # Create axes
        wait=0.2
        group_equation=VGroup(
         MathTex(r"a_c = \mathbf{W}_c^\top \mathbf{x}"),
         MathTex(r"P(y=c \mid x) = \frac{e^{a_c}}{\sum_{k=1}^{C} e^{a_k}}"),
         MathTex(r"\mathbf{W}_c' = \mathbf{W}_c + \mathbf{v}, \quad \forall c"),
         MathTex(r"a_c' = (\mathbf{W}_c + \mathbf{v})^\top \mathbf{x} = \mathbf{W}_c^\top \mathbf{x} + \mathbf{v}^\top \mathbf{x} = a_c + b"),
         MathTex(r"P(y=c \mid x) = \frac{e^{a_c'}}{\sum_k e^{a_k'}} = \frac{e^{a_c + b}}{\sum_k e^{a_k + b}}= \frac{e^{b} \cdot e^{a_c}}{e^{b} \cdot \sum_k e^{a_k}}= \frac{e^{a_c}}{\sum_k e^{a_k}}"),
         MathTex(r"P(y=c \mid x) = \frac{e^{a_c'}}{\sum_k e^{a_k'}} = \frac{e^{a_c}}{\sum_k e^{a_k}}").set_color_by_gradient(BLUE_C,PURPLE_C),
        )
                # Write the first equation
        self.play(Write(group_equation[0]))

        # Transform sequentially
        for i in range(len(group_equation)-1):
            self.play(TransformMatchingTex(group_equation[i], group_equation[i+1],transform_mismatches=True))
            self.wait(wait)

        self.play(Unwrite(group_equation[-1]))

        logit = MathTex(r"a_{c} = \mathbf{W}_c^\top \mathbf{x}")
        self.play(Write( logit ))
        self.wait(wait)
        self.play(FadeOut(logit,shift=UP,scale=0.9))

        ax=3
        axes = Axes(
            x_range=[-ax, ax, ax],   # x-axis range: min, max, step
            y_range=[-ax, ax, ax],   # y-axis range: min, max, step
            x_length=7,
            y_length=7,
            axis_config={"color": WHITE},
            tips=False
        ).shift(RIGHT*3)

        # Create axis labels
        labels = axes.get_axis_labels(x_label="w_{c1}", y_label="w_{c2}")
        labels[0].scale(0.7)  # Make x-label smaller
        labels[1].scale(0.7)  # Make y-label smaller
        # Add to scene
        self.play(Create( axes ), Write( labels ))
        origin=axes.c2p(0,0)

        self.wait(wait)
        
        x = np.array([1.2, -1.8])

        # Diverse weights: some positive, some negative
        w1 = np.array([ -1.7, -0.7])   # mostly positive, slight negative influence
        w2 = np.array([-1.5,  0.9])   # one strong negative, one positive
        w3 = np.array([ 0.3,  1.4])   # mostly positive

        w1_vector=Arrow(start=axes.get_origin(),end=axes.c2p(*w1),color=RED,buff=0,stroke_width=4,tip_length=0.2)
        w2_vector=Arrow(start=axes.get_origin(),end=axes.c2p(*w2),color=GREEN,buff=0,stroke_width=4,tip_length=0.2)
        w3_vector=Arrow(start=axes.get_origin(),end=axes.c2p(*w3),color=BLUE,buff=0,stroke_width=4,tip_length=0.2)

        self.play(AnimationGroup(
            GrowArrow(w1_vector,point_color=WHITE),
            GrowArrow(w2_vector,point_color=WHITE),
            GrowArrow(w3_vector,point_color=WHITE),
            lag_ratio=0.2
        ))

        self.wait(wait)
        size=0.5

        w1_matrix=Matrix(w1.reshape(-1,1)).set_color(RED).scale(size).to_corner(UL).shift(DOWN*0.5)
        w2_matrix=Matrix(w2.reshape(-1,1)).set_color(GREEN).scale(size).next_to(w1_matrix)
        w3_matrix=Matrix(w3.reshape(-1,1)).set_color(BLUE).scale(size).next_to(w2_matrix)
        x_matrix=Matrix(x.reshape(-1,1)).scale(size).next_to(w3_matrix)

        w1_text=MathTex(r"W_1",color=RED).scale(size).next_to(w1_matrix,UP)
        w2_text=MathTex(r"W_2",color=GREEN).scale(size).next_to(w2_matrix,UP)
        w3_text=MathTex(r"W_3",color=BLUE).scale(size).next_to(w3_matrix,UP)
        x_text=MathTex(r"x").scale(size).next_to(x_matrix,UP)

        self.play(AnimationGroup(
            Write(w1_text),
            Write(w1_matrix),
            Write(w2_text),
            Write(w2_matrix),
            Write(w3_text),
            Write(w3_matrix),
            Write(x_matrix),
            Write(x_text),
            lag_ratio=0.2
        ))
        self.wait(wait)

        def softmax(x):
            """Compute softmax with numerical stability"""
            x_max = np.max(x, axis=-1, keepdims=True)
            e_x = np.exp(x - x_max)
            s = e_x / np.sum(e_x, axis=-1, keepdims=True)
            return np.round(s, 2)
        
        W=np.stack((w1,w2,w3),axis=1)
        a=softmax(x@W)
        print(a,x@W)

        labels_chart=["Class 1","Class 2",'Class 3']
        chart_a=BarChart(
            a.flatten(),
            bar_names=labels_chart,
            y_range=[0,1,0.2],
            x_length=4,
            y_length=2.5,
            x_axis_config={"font_size":24},
            bar_colors=[RED, GREEN, BLUE]
        ).scale(0.8).to_edge(LEFT)
        c_bar_a=chart_a.get_bar_labels(font_size=20)
        
        # Add "Before" label above the chart
        before_label = Text("Before", font_size=24, color=WHITE, font="monospace").next_to(chart_a, UP)
        
        self.play(Create(chart_a), Write(c_bar_a), Write(before_label))
        self.wait(wait)

        # Add the v vector
        v=np.array([0.4,0.7])
        v_matrix=Matrix(v.reshape(-1,1)).scale(size).to_edge(UP,buff=1).shift(LEFT*2)
        v_text=MathTex(r"v").scale(size).next_to(v_matrix,UP)
        v_group=VGroup(v_matrix,v_text)
        self.play(Write(v_group))
        self.wait(wait)

        # Show v vector on the graph
        v_vector=Arrow(start=axes.get_origin(),end=axes.c2p(*v),color=ORANGE,buff=0,stroke_width=3,tip_length=0.15)
        v_label=MathTex(r"v",color=ORANGE).scale(0.7).next_to(v_vector.get_end(),UR,buff=0.1)
        self.play(GrowArrow(v_vector), Write(v_label))
        self.wait(wait)

        # Add v to all weight vectors
        w1_new = np.round(w1 + v,2)
        w2_new = np.round(w2 + v,2  )
        w3_new = np.round(w3 + v,2)

        w1_new_vector=Arrow(start=axes.get_origin(),end=axes.c2p(*w1_new),color=RED,buff=0,stroke_width=4,tip_length=0.2)
        w2_new_vector=Arrow(start=axes.get_origin(),end=axes.c2p(*w2_new),color=GREEN,buff=0,stroke_width=4,tip_length=0.2)
        w3_new_vector=Arrow(start=axes.get_origin(),end=axes.c2p(*w3_new),color=BLUE,buff=0,stroke_width=4,tip_length=0.2)

        # Show translation vectors
        trans1=Arrow(start=w1_vector.get_end(),end=w1_new_vector.get_end(),color=ORANGE,buff=0,stroke_width=2,tip_length=0.1)
        trans2=Arrow(start=w2_vector.get_end(),end=w2_new_vector.get_end(),color=ORANGE,buff=0,stroke_width=2,tip_length=0.1) 
        trans3=Arrow(start=w3_vector.get_end(),end=w3_new_vector.get_end(),color=ORANGE,buff=0,stroke_width=2,tip_length=0.1)

        self.play(AnimationGroup(
            GrowArrow(trans1),
            GrowArrow(trans2), 
            GrowArrow(trans3),
            lag_ratio=0.1
        ))
        self.wait(wait)

        # Transform to new vectors
        self.play(AnimationGroup(
            Transform(w1_vector,w1_new_vector),
            Transform(w2_vector,w2_new_vector),
            Transform(w3_vector,w3_new_vector),
            FadeOut(trans1),
            FadeOut(trans2),
            FadeOut(trans3),
            lag_ratio=0.1
        ))
        self.wait(wait)

        # Update the matrices
        w1_new_matrix=Matrix(w1_new.reshape(-1,1)).set_color(RED).scale(size).to_corner(UL).shift(DOWN*0.5)
        w2_new_matrix=Matrix(w2_new.reshape(-1,1)).set_color(GREEN).scale(size).next_to(w1_new_matrix)
        w3_new_matrix=Matrix(w3_new.reshape(-1,1)).set_color(BLUE).scale(size).next_to(w2_new_matrix)

        w1_new_text=MathTex(r"W_1'",color=RED).scale(size).next_to(w1_new_matrix,UP)
        w2_new_text=MathTex(r"W_2'",color=GREEN).scale(size).next_to(w2_new_matrix,UP)
        w3_new_text=MathTex(r"W_3'",color=BLUE).scale(size).next_to(w3_new_matrix,UP)

        self.play(AnimationGroup(
            Transform(w1_text,w1_new_text),
            Transform(w1_matrix,w1_new_matrix),
            Transform(w2_text,w2_new_text),
            Transform(w2_matrix,w2_new_matrix),
            Transform(w3_text,w3_new_text),
            Transform(w3_matrix,w3_new_matrix),
            lag_ratio=0.1
        ))
        self.wait(wait)

        # Calculate new softmax values and update the bar chart
        W_new = np.stack((w1_new, w2_new, w3_new), axis=1)
        a_new = softmax(x @ W_new)
        
        # Update the chart to show the new values (should be identical)
        self.play(
            Transform(before_label, Text("After", font_size=24, color=WHITE, font="monospace").next_to(chart_a, UP)),
            chart_a.animate.change_bar_values(a_new.flatten())
        )
        c_bar_a_new = chart_a.get_bar_labels(font_size=20)
        self.play(Transform(c_bar_a, c_bar_a_new))
        self.wait(wait)

        # Show that values are identical
        identical_text = Text("Probabilities unchanged!", font_size=20, color=GREEN).next_to(chart_a, DOWN)
        self.play(Write(identical_text))
        self.wait(wait*2)

        # --- CLAMPING SECTION ---
        self.play(FadeOut(identical_text))
        self.wait(wait)
        
        # Reset to original vectors but clamp W2 to 0
        w1_orig=np.array([1.5, 1])
        w2_clamp=np.array([0,0])  # Clamp W2 to zero
        w3_orig=np.array([-1.5, 0.8])

        w1_orig_vector=Arrow(start=axes.get_origin(),end=axes.c2p(*w1_orig),color=RED,buff=0,stroke_width=4,tip_length=0.2)
        w2_clamp_vector=Dot(axes.get_origin(),color=GREEN,radius=0.1)  # Show as dot since it's at origin
        w3_orig_vector=Arrow(start=axes.get_origin(),end=axes.c2p(*w3_orig),color=BLUE,buff=0,stroke_width=4,tip_length=0.2)

        # Transform existing vectors to original positions with W2 clamped
        self.play(AnimationGroup(
            Transform(w1_vector,w1_orig_vector),
            Transform(w2_vector,w2_clamp_vector),
            Transform(w3_vector,w3_orig_vector),
            lag_ratio=0.1
        ))
        self.wait(wait)

        # Update matrices to show clamped state
        w1_orig_matrix=Matrix(w1_orig.reshape(-1,1)).set_color(RED).scale(size).to_corner(UL).shift(DOWN*0.5)
        w2_clamp_matrix=Matrix(w2_clamp.reshape(-1,1)).set_color(GREEN).scale(size).next_to(w1_orig_matrix)
        w3_orig_matrix=Matrix(w3_orig.reshape(-1,1)).set_color(BLUE).scale(size).next_to(w2_clamp_matrix)

        w1_orig_text=MathTex(r"W_1",color=RED).scale(size).next_to(w1_orig_matrix,UP)
        w2_clamp_text=MathTex(r"W_2=0",color=GREEN).scale(size).next_to(w2_clamp_matrix,UP)
        w3_orig_text=MathTex(r"W_3",color=BLUE).scale(size).next_to(w3_orig_matrix,UP)

        self.play(AnimationGroup(
            Transform(w1_text,w1_orig_text),
            Transform(w1_matrix,w1_orig_matrix),
            Transform(w2_text,w2_clamp_text),
            Transform(w2_matrix,w2_clamp_matrix),
            Transform(w3_text,w3_orig_text),
            Transform(w3_matrix,w3_orig_matrix),
            lag_ratio=0.1
        ))
        self.wait(wait)

        # Calculate softmax for clamped case and update bar chart
        W_clamp = np.stack((w1_orig, w2_clamp, w3_orig), axis=1)
        a_clamp = softmax(x @ W_clamp)
        
        self.play(
            Transform(before_label, Text("Before (W2 clamped)", font_size=20, color=WHITE, font="monospace").next_to(chart_a, UP)),
            chart_a.animate.change_bar_values(a_clamp.flatten())
        )
        c_bar_a_clamp = chart_a.get_bar_labels(font_size=20)
        self.play(Transform(c_bar_a, c_bar_a_clamp))
        self.wait(wait)

        # Now add v to all vectors except W2 stays at 0 (clamped)
        w1_clamp_new = w1_orig + v
        w2_clamp_new = np.array([0,0])  # W2 remains clamped to 0
        w3_clamp_new = w3_orig + v

        w1_clamp_new_vector=Arrow(start=axes.get_origin(),end=axes.c2p(*w1_clamp_new),color=RED,buff=0,stroke_width=4,tip_length=0.2)
        w2_clamp_new_vector=Dot(axes.get_origin(),color=GREEN,radius=0.1)  # Still at origin
        w3_clamp_new_vector=Arrow(start=axes.get_origin(),end=axes.c2p(*w3_clamp_new),color=BLUE,buff=0,stroke_width=4,tip_length=0.2)

        # Show translation vectors (only for W1 and W3)
        trans_clamp1=Arrow(start=w1_vector.get_end(),end=w1_clamp_new_vector.get_end(),color=ORANGE,buff=0,stroke_width=2,tip_length=0.1)
        trans_clamp3=Arrow(start=w3_vector.get_end(),end=w3_clamp_new_vector.get_end(),color=ORANGE,buff=0,stroke_width=2,tip_length=0.1)

        self.play(AnimationGroup(
            GrowArrow(trans_clamp1),
            GrowArrow(trans_clamp3),
            lag_ratio=0.1
        ))
        self.wait(wait)

        # Transform to new vectors
        self.play(AnimationGroup(
            Transform(w1_vector,w1_clamp_new_vector),
            Transform(w3_vector,w3_clamp_new_vector),
            FadeOut(trans_clamp1),
            FadeOut(trans_clamp3),
            lag_ratio=0.1
        ))
        self.wait(wait)

        # Update matrices for clamped case
        w1_clamp_new_matrix=Matrix(w1_clamp_new.reshape(-1,1)).set_color(RED).scale(size).to_corner(UL).shift(DOWN*0.5)
        w2_clamp_new_matrix=Matrix(w2_clamp_new.reshape(-1,1)).set_color(GREEN).scale(size).next_to(w1_clamp_new_matrix)
        w3_clamp_new_matrix=Matrix(w3_clamp_new.reshape(-1,1)).set_color(BLUE).scale(size).next_to(w2_clamp_new_matrix)

        w1_clamp_new_text=MathTex(r"W_1'",color=RED).scale(size).next_to(w1_clamp_new_matrix,UP)
        w2_clamp_new_text=MathTex(r"W_2=0",color=GREEN).scale(size).next_to(w2_clamp_new_matrix,UP)
        w3_clamp_new_text=MathTex(r"W_3'",color=BLUE).scale(size).next_to(w3_clamp_new_matrix,UP)

        self.play(AnimationGroup(
            Transform(w1_text,w1_clamp_new_text),
            Transform(w1_matrix,w1_clamp_new_matrix),
            Transform(w2_text,w2_clamp_new_text),
            Transform(w2_matrix,w2_clamp_new_matrix),
            Transform(w3_text,w3_clamp_new_text),
            Transform(w3_matrix,w3_clamp_new_matrix),
            lag_ratio=0.1
        ))
        self.wait(wait)

        # Calculate new softmax values for clamped case and update bar chart
        W_clamp_new = np.stack((w1_clamp_new, w2_clamp_new, w3_clamp_new), axis=1)
        a_clamp_new = softmax(x @ W_clamp_new)
        
        self.play(
            Transform(before_label, Text("After (W2 clamped)", font_size=20, color=WHITE, font="monospace").next_to(chart_a, UP)),
            chart_a.animate.change_bar_values(a_clamp_new.flatten())
        )
        c_bar_a_clamp_new = chart_a.get_bar_labels(font_size=20)
        self.play(Transform(c_bar_a, c_bar_a_clamp_new))
        self.wait(wait)

        # Show that values are now different
        different_text = Text("Probabilities changed!", font_size=20, color=RED).next_to(chart_a, DOWN)
        self.play(Write(different_text))
        self.wait(wait*3)
