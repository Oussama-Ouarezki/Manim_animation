from manim import *

# Define custom purple themes
class PurpleThemes(Scene):
    def construct(self):
        self.elegant_purple_gold()
        self.wait(1)
        self.dark_violet_night()
        self.wait(1)
        self.grape_soda()
        self.wait(1)
        self.purple_rainbow()
        self.wait(1)
        self.cyber_violet()
        self.wait(2)

    def elegant_purple_gold(self):
        self.clear()
        purple = "#7D3C98"
        gold = "#F1C40F"
        bg = Rectangle(width=14, height=8, fill_color=BLACK, fill_opacity=1).move_to(ORIGIN)
        text = Text("Elegant Purple & Gold", color=gold).scale(0.9)
        square = Square(color=purple, fill_opacity=0.6, fill_color=purple).next_to(text, DOWN, buff=1)

        self.add(bg, text, square)

    def dark_violet_night(self):
        self.clear()
        dark_purple = "#2E0854"
        neon_purple = "#9B59B6"
        electric_blue = "#00FFFF"
        bg = Rectangle(width=14, height=8, fill_color=dark_purple, fill_opacity=1).move_to(ORIGIN)
        text = Text("Dark Violet Night", color=electric_blue).scale(0.9)
        circle = Circle(radius=1, color=neon_purple, fill_color=neon_purple, fill_opacity=0.5).next_to(text, DOWN, buff=1)

        self.add(bg, text, circle)

    def grape_soda(self):
        self.clear()
        grape = "#6C3483"
        lavender = "#E6E6FA"
        pink = "#F1948A"
        bg = Rectangle(width=14, height=8, fill_color=grape, fill_opacity=1).move_to(ORIGIN)
        text = Text("Grape Soda", color=lavender).scale(0.9)
        square = Square(color=pink, fill_color=pink, fill_opacity=0.7).next_to(text, DOWN, buff=1)

        self.add(bg, text, square)

    def purple_rainbow(self):
        self.clear()
        colors = ["#8E44AD", "#9B59B6", "#BB8FCE", "#D2B4DE"]
        bg = Rectangle(width=14, height=8, fill_color=WHITE, fill_opacity=1).move_to(ORIGIN)
        text = Text("Purple Rainbow").scale(0.9)
        text.set_color_by_gradient(*colors)
        circle = Circle(radius=1)
        circle.set_color_by_gradient(*colors)
        circle.set_fill(colors[2], opacity=0.5)
        circle.next_to(text, DOWN, buff=1)

        self.add(bg, text, circle)

    def cyber_violet(self):
        self.clear()
        black = "#0D0D0D"
        violet = "#8A2BE2"
        cyan = "#00FFFF"
        bg = Rectangle(width=14, height=8, fill_color=black, fill_opacity=1).move_to(ORIGIN)
        text = Text("Cyber Violet", color=cyan).scale(0.9)
        square = Square(color=violet, fill_color=violet, fill_opacity=0.6).next_to(text, DOWN, buff=1)

        self.add(bg, text, square)
