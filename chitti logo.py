import turtle
p = turtle.Turtle()
c = turtle.Screen()

#pill
p.color("black")
p.width(20)
p.penup()
p.goto(-150,100)
p.pendown()
p.fillcolor("yellow")
p.begin_fill()
p.forward(300)
p.left(90)
for i in range(180):
    p.left(1)
    p.forward(2.6)
p.end_fill()
p.forward(200)
for i in range(180):
    p.left(1)
    p.forward(2.6)
p.forward(200)

#smile
p.penup()
p.goto(-100,-100)
p.pendown()
p.width(10)
p.right(90)
p.right(90)
for i in range(180):
    p.left(1)
    p.forward(1.8)

#eyes
p.penup()
p.goto(-80,20)
p.pendown()
p.width(23)
p.right(90)
p.right(90)
p.forward(40)

p.penup()
p.goto(80,20)
p.pendown()
p.forward(40)

turtle.done()
