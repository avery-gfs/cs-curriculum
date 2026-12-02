import turtle

turtle.shape("turtle")

sides = 0
turtle.backward(40)

while sides < 8:
    turtle.forward(40)
    turtle.left(110)
    turtle.forward(40)
    turtle.right(155)
    sides += 1

turtle.hideturtle()
turtle.done()
