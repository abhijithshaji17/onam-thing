import turtle
import math
import random

# Setup screen
screen = turtle.Screen()
screen.bgcolor("white")
screen.title("Complete Circular Athapookkalam with Bold Glitter Dots")

# Create main turtle
kalam = turtle.Turtle()
kalam.speed(0)
kalam.width(2)
kalam.hideturtle()

# Create glitter turtle
glitter = turtle.Turtle()
glitter.speed(0)
glitter.hideturtle()

# Colors for layers and glitter
layer_colors = ["orange", "red", "yellow", "pink", "purple", "blue", "green", "gold", "violet", "cyan"]
glitter_colors = ["gold", "white", "light yellow", "light blue", "silver", "light pink", "light cyan"]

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

def draw_glitter_ring(inner_radius, outer_radius, dots=36, dot_size=15):
    angle_step = 360 / dots
    radius = (inner_radius + outer_radius) / 2

    for i in range(dots):
        theta = math.radians(i * angle_step + random.uniform(-2, 2))  # Slight randomness
        x = radius * math.cos(theta)
        y = radius * math.sin(theta)

        glitter.penup()
        glitter.goto(x, y)
        glitter.dot(dot_size, random.choice(glitter_colors))

def draw_athapookkalam(num_layers=6):
    draw_center_circle(30, "maroon")
    prev_radius = 30

    for i in range(1, num_layers + 1):
        layer_radius = i * 50
        petal_radius = 20 + i * 2
        num_petals = 6 + i * 4
        color = layer_colors[i % len(layer_colors)]

        # Draw bold glitter dots between layers
        draw_glitter_ring(prev_radius + 15, layer_radius - 15, dots=36 + i * 2, dot_size=15)

        # Draw flower petal layer
        draw_layer(layer_radius, petal_radius, num_petals, color)

        prev_radius = layer_radius

# Draw it all
draw_athapookkalam(7)

# Exit on click
turtle.done()
