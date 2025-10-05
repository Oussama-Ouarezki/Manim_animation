from manim import *
import numpy as np
import math

class BlockCollision(MovingCameraScene):
    def construct(self):
        # Parameters
       
        
        self.camera.frame.scale(2)
        m1 = 10 # Mass of big block
        m2 = 1   # Mass of small block
        v1 = -2  # Initial velocity of big block
        v2 = 0   # Initial velocity of small block
        x1 = 5   # Initial position of big block
        x2 = 3   # Initial position of small block
        
        # Create blocks
        big_block = Rectangle(
            height=1, width=1, 
            fill_color=BLUE_E, fill_opacity=1,
            stroke_color=WHITE, stroke_width=2
        )
        small_block = Rectangle(
            height=0.5, width=0.5,
            fill_color=GREY_BROWN, fill_opacity=1,
            stroke_color=WHITE, stroke_width=2
        )
        
        # Position blocks
        big_block.move_to(x1 * RIGHT + 0.5 * UP)
        small_block.move_to(x2 * RIGHT + 0.25 * UP)
        
        # Create floor
        floor = Line(LEFT * 10, RIGHT * 10).shift(DOWN * 0.5)
        wall = Line(DOWN * 0.5, UP * 1.5).shift(LEFT * 10)
        
        # Add objects to scene
        self.add(floor, wall, big_block, small_block)
        
        # Collision detection function
        def update_blocks(b1, b2, dt):
            nonlocal v1, v2, x1, x2
            
            # Update positions
            x1 += v1 * dt
            x2 += v2 * dt
            
            # Check for collision between blocks
            if abs(x1 - x2) < (b1.width + b2.width)/2:
                # Elastic collision equations
                new_v1 = ((m1 - m2)*v1 + 2*m2*v2)/(m1 + m2)
                new_v2 = ((m2 - m1)*v2 + 2*m1*v1)/(m1 + m2)
                v1, v2 = new_v1, new_v2
            
            # Check for collision with wall
            if x2 - b2.width/2 < -10:
                v2 = -v2  # Perfectly elastic collision with wall
            
            # Update block positions
            b1.move_to(x1 * RIGHT + b1.height/2 * UP)
            b2.move_to(x2 * RIGHT + b2.height/2 * UP)
        
        # Add updaters
        big_block.add_updater(lambda b, dt: update_blocks(big_block, small_block, dt))
        small_block.add_updater(lambda b, dt: update_blocks(big_block, small_block, dt))
        
        # Add velocity labels
        v1_label = DecimalNumber(v1, num_decimal_places=2)
        v2_label = DecimalNumber(v2, num_decimal_places=2)
        v1_label.next_to(big_block, UP)
        v2_label.next_to(small_block, UP)
        
        # Add mass labels
        m1_label = Tex(f"{m1} kg").next_to(big_block, DOWN)
        m2_label = Tex(f"{m2} kg").next_to(small_block, DOWN)
        
        self.add(v1_label, v2_label, m1_label, m2_label)
        
        # Update velocity labels
        def update_labels():
            v1_label.set_value(v1).next_to(big_block, UP)
            v2_label.set_value(v2).next_to(small_block, UP)
        
        # Add label updater
        def update_all(dt):
            update_labels()
        
        self.add_updater(update_all)
        
        # Run animation
        self.wait(10)
        
        # Remove updaters
        big_block.clear_updaters()
        small_block.clear_updaters()
        self.remove_updater(update_all)  # Correct way to remove the scene updater