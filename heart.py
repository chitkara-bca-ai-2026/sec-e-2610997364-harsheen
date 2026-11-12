import turtle
import math

screen = turtle.Screen()
screen.bgcolor("black")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()
t.penup()

for scale in range(11, 17):

    # Gradient: light pink → red
    ratio = (scale - 11) / (17 - 11)

    red = 255
    green = int(182 * (1 - ratio))
    blue = int(193 * (1 - ratio))

    t.color(red / 255, green / 255, blue / 255)

    for i in range(120):
        angle = i * (math.pi * 2) / 120

        x = 16 * (math.sin(angle) ** 3) * scale

        y = (
            13 * math.cos(angle)
            - 5 * math.cos(2 * angle)
            - 2 * math.cos(3 * angle)
            - math.cos(4 * angle)
        ) * scale

        t.goto(x, y)

        t.write(
            "I love you",
            align="center",
            font=("Arial", 8, "bold")
        )

turtle.done()