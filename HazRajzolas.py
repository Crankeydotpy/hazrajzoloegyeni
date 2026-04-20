import turtle as t

t.color("red")
t.speed(0)
t.pensize(2)
#negyzet
i = 0

while i < 4:
    t.forward(100)
    t.right(90)
    i += 1
#teto
t.left(45)
t.forward(75)
t.right(90)
t.forward(75)
t.done()