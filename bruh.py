from turtle import*
def halupa(cord1, cord2):
    penup()
    goto(cord1, cord2)
    pendown()
    color('yellow')
    begin_fill()
    for i in range (4):   
        forward(50)
        right(90)
    end_fill()
    color('brown')
    begin_fill()
    for i in range(3):
        forward(50)
        left(120)
    end_fill()
def colnce(cord1, cord2):
    penup()
    goto(cord1, cord2)
    pendown()
    begin_fill()
    color('yellow')
    circle (40)
    end_fill()
def kustkrutoi(cord1, cord2,):
    penup()
    goto(cord1, cord2)
    pendown()
    
    for  i in range(3):
        begin_fill()
        color('forestgreen')
        circle(30)
        end_fill()
        penup()
        forward(40)
        pendown()
def fon ():
    pensize(100000)
    color('blue')
    forward(1)

    pensize(5)
    color('green')
    begin_fill()
    penup()
    goto(-500,0)
    pendown()

    for i in range (4):
        forward (1000)
        right(90)
    end_fill()
