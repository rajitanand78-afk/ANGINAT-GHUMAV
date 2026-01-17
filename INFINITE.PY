import turtle

t = turtle.Turtle()
t.speed(0)

d = 1

start=str(input("TYPE 'START': "))

while start=='start'.lower():
    t.forward(d)
    t.left(20)
    d += 1
