import math
import turtle
import random
import time

def hearta(k):
    return 15 * math.sin(k)**3

def heartb(k):
    return 12 * math.cos(k) - 5 * math.cos(2*k) - 2 * math.cos(3*k) - math.cos(4*k)

# Setup the screen
screen = turtle.Screen()
screen.setup(800, 800)
screen.bgcolor('black')
screen.title('Lines Forming Heart')
screen.tracer(0)

# Create turtle for drawing
line_turtle = turtle.Turtle()
line_turtle.hideturtle()
line_turtle.speed(0)
line_turtle.width(1)

# Create turtle for background design
bg_turtle = turtle.Turtle()
bg_turtle.hideturtle()
bg_turtle.speed(0)
bg_turtle.width(1)

def draw_background_design():
    """Draw beautiful animated galaxy background"""
    bg_turtle.clear()
    
    current_time = time.time()
    
    # Draw galaxy spiral arms
    for arm in range(3):  # 3 spiral arms
        arm_offset = arm * 120  # 120 degrees between arms
        
        for i in range(50):  # Points along each spiral arm
            # Spiral parameters
            angle = arm_offset + i * 7  # Spiral angle
            radius = 20 + i * 8  # Expanding radius
            
            # Add smooth wave motion
            wave = math.sin(current_time * 0.5 + i * 0.1) * 10
            radius += wave
            
            # Calculate position
            x = radius * math.cos(math.radians(angle + current_time * 10))  # Slow rotation
            y = radius * math.sin(math.radians(angle + current_time * 10))
            
            # Draw galaxy point
            bg_turtle.penup()
            bg_turtle.goto(x, y)
            bg_turtle.pendown()
            
            # Gradient colors from center to edge
            if i < 10:
                color = '#E1BEE7'  # Light purple center
            elif i < 25:
                color = '#BA68C8'  # Medium purple
            else:
                color = '#7B1FA2'  # Dark purple edge
                
            # Twinkling effect
            size = 3 + abs(math.sin(current_time * 2 + i * 0.2)) * 3
            bg_turtle.dot(size, color)
    
    # Draw flowing star streams
    for stream in range(5):
        stream_angle = current_time * 0.4 + stream * 72
        
        for i in range(20):
            # Flowing motion along stream
            flow_offset = i * 15 + current_time * 20
            radius = 100 + flow_offset % 200
            
            x = radius * math.cos(math.radians(stream_angle + flow_offset * 2))
            y = radius * math.sin(math.radians(stream_angle + flow_offset * 2))
            
            bg_turtle.penup()
            bg_turtle.goto(x, y)
            bg_turtle.pendown()
            
            # Star colors
            star_colors = ['#FFFFFF', '#F3E5F5', '#E1BEE7', '#CE93D8']
            color = star_colors[i % len(star_colors)]
            
            # Pulsing size
            size = 1 + abs(math.sin(current_time * 3 + i * 0.5)) * 2
            bg_turtle.dot(size, color)
    
    screen.update()

def draw_lines_forming_heart():
    """Draw many individual lines that form a heart shape"""
    line_turtle.clear()
    
    # Generate heart points
    points = []
    for i in range(200):  # More points for smoother heart
        k = i * 2 * math.pi / 200
        x = hearta(k) * 15
        y = heartb(k) * 15
        points.append((x, y))
    
    # Draw lines from center to heart points (first 25 seconds)
    center_x, center_y = 0, -50
    
    for i in range(len(points)):
        # Update galaxy animation
        draw_background_design()
        
        # Red shades for heart
        red_shades = ['#FF0000', '#DC143C', '#B22222', '#FF6B6B', '#FF4444', '#CC0000']
        color = random.choice(red_shades)
        line_turtle.color(color)
        
        # Draw line from center to heart point
        line_turtle.penup()
        line_turtle.goto(center_x, center_y)
        line_turtle.pendown()
        line_turtle.goto(points[i])
        
        screen.update()
        time.sleep(0.125)  # 0.125 seconds * 200 lines = 25 seconds
    
    # Draw connecting lines between heart points (next 25 seconds)
    for i in range(len(points)):
        # Update galaxy animation
        draw_background_design()
        
        next_i = (i + 1) % len(points)
        
        # Red shades for heart
        red_shades = ['#FF0000', '#DC143C', '#B22222', '#FF6B6B', '#FF4444', '#CC0000']
        color = random.choice(red_shades)
        line_turtle.color(color)
        
        # Draw line between consecutive heart points
        line_turtle.penup()
        line_turtle.goto(points[i])
        line_turtle.pendown()
        line_turtle.goto(points[next_i])
        
        screen.update()
        time.sleep(0.125)  # 0.125 seconds * 200 lines = 25 seconds

# Start the animation
print("Drawing heart with galaxy background...")
print("Watch as red heart forms over 50 seconds!")
print("Close the window when done.")

# Start the animation
draw_lines_forming_heart()

# Keep the window open to see the final result
turtle.done()
