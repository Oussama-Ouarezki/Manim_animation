from manim import *

class Mle(Scene):
    def construct(self):
        axes=Axes(x_range=[0,1,0.1],y_range=[0,0.1] ).add_coordinates()
        self.play(Create(axes))


        f=lambda x:x**i*(1-x)**i
        for i in range(5):
            if i == 0:
                graph_old=axes.plot(f)
                self.play(Create(graph_old))
            graph=axes.plot(f)
            self.play(ReplacementTransform(graph_old,graph))
            graph_old=graph

        self.wait(1)

import numpy as np
from scipy.optimize import minimize_scalar

class Me(Scene):
    def construct(self):
        axes = Axes(
             x_range=[0, 1, 0.1],
            y_range=[0, 1,],
            axis_config={"include_tip": False}
        ).add_coordinates().scale(0.8).to_edge(DOWN,buff=1)

        self.play(Create(axes))

        graph_old = None
        
        zeros=0
        ones=0
        graph_old=None

        true_param_c2p=axes.c2p(0.5,0)
        dot=Dot(color=RED_C).move_to(true_param_c2p)
        text_p=MathTex(r"True P").set_color_by_gradient(YELLOW_C,RED_C).scale(0.8).next_to(true_param_c2p,DOWN,buff=0.6)


        np.random.seed(42)
        n=6
        for i in range(n):
            sample=np.random.binomial(1,0.5,1)
            if sample[0]==1:
                ones+=1
            else:
                zeros+=1

            f=lambda x:x**ones*(1-x)**zeros

            t=MathTex(rf"y={sample[0]}").set_color_by_gradient(BLUE,PURPLE_C).to_corner(UL).shift(RIGHT*2)
            equation=MathTex(rf"L(p)=p^{ones}\cdot(1-p)^{zeros}").set_color_by_gradient(PURPLE_C,BLUE).to_corner(UR).shift(LEFT*2.5)

            res = minimize_scalar(lambda x: -f(x), bounds=(0, 1), method="bounded")
            max_val = -res.fun if res.success and res.fun is not None else 1.0

            f_norm=lambda x:f(x)/max_val
            graph=axes.plot(f_norm)

            if i==0:

                self.play(Create(graph ),Write(text_p),Create(dot))
                self.play(Write(t),Write(equation))
            else:
                self.play(ReplacementTransform(graph_old,graph),ReplacementTransform(t_old,t),ReplacementTransform(equation_old,equation),run_time=0.8)
                self.play(Wiggle(t))

            graph_old=graph
            equation_old=equation

            t_old=t

            if i == n-1:
                # y coordinates 
                y=f_norm(0.5)
                y_c2p=axes.c2p(0.5,y)
                dot1=Dot(y_c2p,color=RED_C)
                text_dot_max=Text("Maximum of the function",color=YELLOW,font_size=(25)).next_to(dot1,UP)
                self.play(Create(dot1),Write(text_dot_max)) 
                self.wait(0.2)

                
        
        self.play(*[FadeOut(obj,shift=DOWN,run_time=1) for obj in self.mobjects])
