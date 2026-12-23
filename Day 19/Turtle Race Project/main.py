from turtle import Turtle, Screen
import random

is_race_on = False
screen=Screen()
screen.setup(width=500,height=400)
colours=["red","orange","yellow","green","blue","purple"]
user_bet=screen.textinput(title="Make Your Bet", prompt="Which turtle will win the race? Red, Orange, Yellow, Green, Blue, or Purple.\n Enter a colour:\n")

if user_bet:
    user_bet=user_bet.lower()

while user_bet is not None and user_bet not in colours:
    user_bet = screen.textinput(title="Make Your Bet", prompt="Sorry that wasn't an option. Pick either red, orange, yellow, green, blue, or purple:\n")
    if user_bet:
        user_bet=user_bet.lower()

y_positions=[-180,-108,-36,36,108,180]
turtles=[]

def random_colour():
    colour=random.choice(colours)
    colours.remove(colour)
    return colour

for turtle_index in range(0,6):
    new_turtle=Turtle(shape="turtle")
    new_turtle.penup()
    new_turtle.color(random_colour())
    new_turtle.goto(x=-230, y=y_positions[turtle_index])
    turtles.append(new_turtle)


if user_bet:
    is_race_on = True

while is_race_on:

    for turtle in turtles:
        random_movement=random.randint(0,10)
        turtle.forward(random_movement)

    leader=turtles[0]
    for turtle in turtles:
        if turtle.xcor()>leader.xcor():
            leader=turtle

    if leader.xcor()>230:
        is_race_on = False
        winning_colour=leader.pencolor()
        if winning_colour==user_bet:
            print(f"Congratulations! The {winning_colour} turtle won the race!")
        else:
            print(f"You've lost! The {winning_colour} turtle is the winner!")


screen.exitonclick()

