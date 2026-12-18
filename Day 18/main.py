import random
from turtle import Turtle, Screen


tim = Turtle()
screen = Screen()

screen.colormode(255)
tim.shape("turtle")
tim.color("azure4")
tim.speed(0)

start_x=-275
start_y=225

tim.penup()
tim.goto(start_x,start_y)

#import colorgram

#colour_extract=colorgram.extract('image.jpg',30)
#rgb_tuplets=[]

#for colour in colour_extract:
    #r=colour.rgb.r
    #g=colour.rgb.g
    #b=colour.rgb.b
    #rgb=(r,g,b)
    #rgb_tuplets.append(rgb)

#print(rgb_tuplets)

rgb_tuplets=[(208, 160, 82), (54, 89, 131), (146, 91, 40), (140, 26, 48), (222, 206, 108), (132, 177, 203), (158, 45, 83), (47, 55, 103), (167, 160, 38), (128, 189, 143), (84, 20, 44), (36, 42, 70), (187, 93, 105), (187, 139, 170), (84, 123, 181), (59, 39, 31), (78, 153, 165), (88, 157, 91), (195, 79, 72), (45, 74, 78), (161, 202, 220), (80, 73, 44), (57, 131, 121), (218, 176, 188), (220, 183, 166), (166, 207, 165)]




def line():
    for _ in range(10):
        tim.forward(50)
        tim.dot(20,random.choice(rgb_tuplets))
    tim.goto(start_x,tim.ycor()-50)

def square():
    for shape in range(10):
        line()
    tim.hideturtle()

square()

screen.exitonclick()