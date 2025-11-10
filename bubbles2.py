from turtle import *
from random import randint

width(3)
colors = ["red", "green", "blue", "yellow", "magenta", "cyan", "white"]
for i in range(100):
    penup()
    r = randint(10, 50)
    setx(randint(-200, 200))
    sety(randint(-200, 200))
    color(colors[randint(0, len(colors) - 1)])

    pendown()
    circle(r)
exitonclick()
