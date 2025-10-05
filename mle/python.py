from manim import *

class Coll(Scene):
    def construct(self):

        circle1=Circle().to_edge(RIGHT)
        c1=circle1.get_center()
        dot1=Dot().move_to(c1)
        self.add(circle1,dot1)



        circle2=Circle().to_edge(LEFT)
        c2=circle2.get_center()
        dot2=Dot().move_to(c2)
        self.add(circle2,dot2)

        print(c1,circle2)

        l1=Line(start=c1,end=circle1.get_left())
        self.add(l1)


        l2=Line(start=c2,end=circle2.get_right())
        self.add(l2)




        def mo(m,dt):
                return m.shift(LEFT*2*dt)





        circle1.add_updater(lambda m,dt:mo(m,dt))
        circle2.add_updater(lambda m,dt:m.shift(RIGHT*2*dt))

        self.wait(2.3333333333)

        circle1.clear_updaters()
        circle2.clear_updaters()
        circle2.add_updater(lambda m,dt:mo(m,dt))
        circle1.add_updater(lambda m,dt:m.shift(RIGHT*2*dt))

        self.wait(2.3333333333)
