from manim import *
import numpy as np

class reg(Scene):
    def construct(self):

        equation=MathTex(r"y=w^T \cdot x+b")
    
        x_rang=[0,10]
        y_rang=[0,10]

        self.play(Write(equation))
        self.play(equation.animate.scale(0.7).to_edge(UP))


        #creating the graph
        axes=Axes(x_range=x_rang,y_range=y_rang)
        self.play(Create(axes))

        #creating the graph
        slope=2
        intercept=0
        linear_reg=lambda x:slope*x+intercept
        graph_linear_reg=axes.plot(x_range=x_rang,function=linear_reg) # here is a problem idk why like function ploting more than 0,10
        self.play(Create(graph_linear_reg))

        #logsitic regression part
        logistic_reg_equation=MathTex(r"\frac{1}{1+e^{-( w^T \cdot x+b )}}")
        logistic_reg_equation.scale(0.7).to_edge(UP)
        function_logistic=lambda x:1/(1+np.exp(-linear_reg(x)))
        axes_logistic=Axes(x_range=[-3,3],y_range=[0,1])
        graph_logistic_reg=axes_logistic.plot(function_logistic,x_range=[-3,3])

        self.play(ReplacementTransform(equation,logistic_reg_equation))
        self.play(

            ReplacementTransform(axes,axes_logistic), 
            ReplacementTransform(graph_linear_reg,graph_logistic_reg ))
        
