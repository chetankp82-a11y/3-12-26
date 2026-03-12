import turtle
turtle.Screen().bgcolor("cadet blue")
turtle.Screen().setup(300,400)
turtle.color("white")
polygon = turtle.Turtle()

sides = 6
length = 70
angle = 360 / sides

for i in range(sides):
    polygon.forward(length)
    polygon.left(angle)

turtle.done()