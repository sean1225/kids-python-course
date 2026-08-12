import turtle

turtle.pensize(2)
turtle.color("blue","lightblue")
turtle.begin_fill()
for _ in range(4):
    turtle.forward(100)
    turtle.right(90)
turtle.end_fill()

turtle.hideturtle()
turtle.done()