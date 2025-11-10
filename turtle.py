from traceback import format_exception
import turtle
from turtle import *

n = input()
if n == 'круг':
    circle(200)
elif n == "квадрат":
    forward(200)
    left(90)
    forward(200)
    left(90)
    forward(200)
    left(90)
    forward(200)
else:
    penup()
