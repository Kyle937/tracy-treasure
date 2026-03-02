from turtle import *
import random

# setup

print("how big would you like the game to be?")
print("the size will be (8 x your input) pixels big")
print("sugested size: 50")
max = int(input()) * 4
speed(max)
turtlesize(max/150)
shape("turtle")
pensize(max // 25)
bgcolor("blue")
setup(max*3,max*3)
color("tan")
goto(max+25,max+25)
begin_fill()
right(90)
forward(max * 2 + 50)
right(90)
forward(max * 2 + 50)
right(90)
forward(max * 2 + 50)
right(90)
forward(max * 2 + 50)
color("lime")
end_fill()
penup()
goto(0,0)
speed(max//100)
color("black")
xSelecting = False
ySelecting = False

# target

target_x = random.randint(-max,max)
target_y = random.randint(-max,max)
target_range2 = max // 5 * 3
target_range = max // 10 * 3
# print("this is used for testing", target_x, target_y)

# func

def hit_target(x,y):
    towards(x,y)
    goto(x,y)
    return abs(x - target_x) < target_range and abs(y - target_y) < target_range

def hit_target_2(x,y):
    towards(x,y)
    goto(x,y)
    return abs(x - target_x) < target_range2 and abs(y - target_y) < target_range2

def hit_target_exact(x,y):
    towards(x,y)
    goto(x,y)
    return abs(x - target_x) == 0 and abs(y - target_y) == 0

def mark():
    speed(max//5)
    pendown()
    left(45)
    forward(max//20)
    backward(max//10)
    forward(max//20)
    left(90)
    forward(max//20)
    backward(max//10)
    forward(max//20)
    right(135)
    penup()
    color("black")
    speed(max//100)

def returnToCenter():
    towards(0,0)
    goto(0,0)

# inputs

searching = True
while searching:
    print("where on the horisontal line? -")
    xSelecting = True
    while xSelecting:
        xAxis = input()
        if int(xAxis) > -max -1 and int(xAxis) < max + 1:
            xSelecting = False
        else:
            print("thats too close to the water to be it (" + str(max), "to -" + str(max) + ")")

    print("where on the virticle line |")
    ySelecting = True
    while ySelecting:
        yAxis = input()
        if int(yAxis) > -max -1 and int(yAxis) < max + 1:
            ySelecting = False
        else:
            print("thats too close to the water to be it (" + str(max), "to -" + str(max) + ")")

    if hit_target_exact(int(xAxis),int(yAxis)):
        print("found the dabloons :D (perfect win)")
        color("white")
        mark()
        returnToCenter()
        searching = False
    
    elif hit_target(int(xAxis),int(yAxis)):
        print("found the dabloons :D (win)")
        color("yellow")
        mark()
        returnToCenter()
        searching = False

    elif hit_target_2(int(xAxis),int(yAxis)):
        print("nothing here but the radar is going wild (close)")
        color("orange")
        mark()
        returnToCenter()

    else:
        print("nothing here (miss)")
        color("red")
        mark()
        returnToCenter()
        
right(90)
forward(max * 3)
hideturtle()
print("from here you can see your attempts")
done()