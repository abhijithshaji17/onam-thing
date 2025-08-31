import turtle
import math
import random

# Setup screen
screen = turtle.Screen()
screen.bgcolor("white")
screen.title("Athapookkalam with Thick Radial Lines")

# Main turtle for petals
kalam = turtle.Turtle()
kalam.speed(0)
kalam.width(2)
kalam.hideturtle()

# Turtle for lines
liner = turtle.Turtle()
liner.speed(0)
liner.hideturtle()
liner.width(8)  # Adjust thickness of lines

# Color palettes
layer_colors = ["orange", "red", "yellow", "pink", "purple", "blue", "green", "gold", "violet", "cyan"]
line_colors = ["light grey", "gold", "silver", "sky blue", "light yellow"]

def draw_petal(petal_radius, color):
    kalam.color(color)
    kalam.begin_fill()
    for _ in range(2):
        kalam.circle(petal_radius, 60)
        kalam.left(120)
    kalam.end_fill()

def draw_layer(radius_from_center, petal_radius, num_petals, color):
    angle = 360 / num_petals
    for i in range(num_petals):
        kalam.penup()
        theta = math.radians(i * angle)
        x = radius_from_center * math.cos(theta)
        y = radius_from_center * math.sin(theta)
        kalam.goto(x, y)
        kalam.setheading(i * angle)
        kalam.pendown()
        draw_petal(petal_radius, color)

def draw_center_circle(radius, color):
    kalam.penup()
    kalam.goto(0, -radius)
    kalam.setheading(0)
    kalam.pendown()
    kalam.color(color)
    kalam.begin_fill()
    kalam.circle(radius)
    kalam.end_fill()

def draw_radial_lines(inner_radius, outer_radius, num_lines=72):
    angle_step = 360 / num_lines
    for i in range(num_lines):
        theta = math.radians(i * angle_step)
        x1 = inner_radius * math.cos(theta)
        y1 = inner_radius * math.sin(theta)
        x2 = outer_radius * math.cos(theta)
        y2 = outer_radius * math.sin(theta)

        liner.penup()
        liner.goto(x1, y1)
        liner.pendown()
        liner.color(random.choice(line_colors))
        liner.goto(x2, y2)

def draw_athapookkalam(num_layers=6):
    draw_center_circle(30, "maroon")
    prev_radius = 30

    for i in range(1, num_layers + 1):
        layer_radius = i * 50
        petal_radius = 20 + i * 2
        num_petals = 6 + i * 4
        color = layer_colors[i % len(layer_colors)]

        # Draw thick radial lines between layers
        draw_radial_lines(prev_radius + 10, layer_radius - 10, num_lines=72 + i * 4)

        # Draw the flower petal layer
        draw_layer(layer_radius, petal_radius, num_petals, color)
        prev_radius = layer_radius

# Draw it all
draw_athapookkalam(7)

# Exit on click
turtle.done()
