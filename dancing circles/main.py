import turtle
import random
import time
turtle.colormode(255)

pen=turtle.Turtle()
paper=turtle.Screen()
paper.bgcolor("Black")
pen.speed(100)
r=random.randint(0,255)
g=random.randint(0,255)
b=random.randint(0,255)

def draw_circle():
    pen.up()
    pen.goto(random.randint(-200,200),random.randint(-200,200))
    pen.color(r/255,g/255,b/255)
    pen.begin_fill()
    pen.down()
    pen.circle(random.randint(50,70))
    pen.end_fill()
    pen.hideturtle()


for i in range(50):
    draw_circle()
    time.sleep(0.8)
    pen.clear()

turtle.done()
