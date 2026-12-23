from turtle import Turtle, Screen

sheldon = Turtle()
screen = Screen()

sheldon.shape("turtle")
sheldon.color("AntiqueWhite4")
sheldon.pencolor("black")
sheldon.speed(3)

screen.listen()

def move_forwards():
    sheldon.forward(20)

def move_backwards():
    sheldon.backward(20)

def counterclockwise():
    sheldon.left(10)
def clockwise():
    sheldon.right(10)

def reset():
    sheldon.clear()
    sheldon.penup()
    sheldon.home()
    sheldon.pendown()


screen.onkeypress(key="w",fun=move_forwards)
screen.onkeypress(key="s",fun=move_backwards)
screen.onkey(key="a",fun=counterclockwise)
screen.onkey(key="d",fun=clockwise)
screen.onkey(key="c",fun=reset)




screen.exitonclick()