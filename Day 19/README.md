# Etch-a-Sketch and Turtle Race: Event Listeners and Multiple Instances

## Overview

Day 19 of Dr. Angela Yu's *100 Days of Code: The Complete Python Pro Bootcamp* has two projects, both built with Python's `turtle` module. Each one focuses on a different skill.

| Project | What it does | Main skill |
|---------|--------------|------------|
| [Etch-a-Sketch](#project-1-etch-a-sketch) | A drawing toy controlled with the keyboard | Event listeners and higher-order functions |
| [Turtle Race](#project-2-turtle-race) | A betting game where six turtles race across the screen | Multiple instances of the same class |

In my [Day 18 project](../Day%2018), one turtle painted a picture without any input from the user. In Day 19, the user is in control: they draw with the keys in the first project, and place a bet in the second.

---

## How to Use Them

There are two ways to try each project.

### Option 1: Use them in your browser (no installation)

- **[Launch the Etch-a-Sketch](https://stentorcoeruleus.github.io/100-Days-of-Python/Day%2019/Etch%20a%20Sketch%20Project/)**
- **[Launch the Turtle Race](https://stentorcoeruleus.github.io/100-Days-of-Python/Day%2019/Turtle%20Race%20Project/)**

These run the Python code directly in your web browser using [Pyodide](https://pyodide.org/). Python takes a few seconds to load. The Etch-a-Sketch also has on-screen buttons, so it can be used on a phone. In the Turtle Race, click **Race again** to place a new bet.

The pages work in any modern browser, including Chrome, Edge, Firefox and Safari.

### Option 2: Run them on your computer with Python 3

**Requirements**

- **Python 3.6 or newer**. You can download it from [python.org](https://www.python.org/downloads/). On Windows, tick **"Add Python to PATH"** during installation.
- A terminal, command prompt, or Python-compatible IDE (e.g. PyCharm, VS Code or IDLE)

No external libraries are needed. `turtle` and `random` are both part of Python's standard library. On some Linux systems, `turtle` needs Tkinter, which you can install with `sudo apt install python3-tk`.

**Installation and Execution**

1. Download the project files in one of two ways:
   - **Download ZIP:** on the repository's main page, click the green Code button, then Download ZIP, and extract the folder.
   - **Clone the repository** using Git:
```bash
git clone https://github.com/StentorCoeruleus/100-Days-of-Python.git
```
2. Open a terminal in the folder of the project you want to run, then run its Python file.

   For the Etch-a-Sketch:
```bash
cd "100-Days-of-Python/Day 19/Etch a Sketch Project"
python etch.py
```
   For the Turtle Race:
```bash
cd "100-Days-of-Python/Day 19/Turtle Race Project"
python main.py
```
   On macOS or Linux, you may need to type `python3` instead of `python`.
3. A window opens with the project inside. Click anywhere in the window to close it when you've finished. The Turtle Race prints its result in the terminal.

---

## Project 1: Etch-a-Sketch

### Controls

| Key | What happens |
|-----|--------------|
| `W` | Moves forwards 20 pixels, drawing a line |
| `S` | Moves backwards 20 pixels, drawing a line |
| `A` | Turns 10 degrees anticlockwise |
| `D` | Turns 10 degrees clockwise |
| `C` | Clears the drawing and returns the turtle to the centre |

On a computer, the keys only work in lower case, so Caps Lock needs to be off. The browser version accepts both.

### How It Works

**1. Setting up.** `etch.py` creates a turtle called `sheldon` and a `Screen` object. `screen.listen()` tells the window to start listening for key presses.

**2. Writing a function for each action.** Each movement has its own short function, for example:

```python
def move_forwards():
    sheldon.forward(20)
```

**3. Linking keys to functions.** Each key is then connected to its function:

```python
screen.onkeypress(key="w",fun=move_forwards)
screen.onkey(key="a",fun=counterclockwise)
```

`onkeypress()` runs its function when the key is pressed down, and repeats while it's held, so holding `W` or `S` draws one long line. `onkey()` runs when the key is released, so each tap of `A` or `D` gives one precise 10 degree turn.

**4. Clearing the screen.** `reset()` erases the drawing, then lifts the pen before sending the turtle home, so that the journey back to the centre doesn't leave a line:

```python
def reset():
    sheldon.clear()
    sheldon.penup()
    sheldon.home()
    sheldon.pendown()
```

### Skills Learned

- **Event listeners:** the program doesn't run from top to bottom and stop. It waits, and reacts whenever the user presses a key.
- **Higher-order functions:** `onkey()` and `onkeypress()` take another function as an input.
- **Passing a function without calling it:** `fun=move_forwards` has no brackets. With brackets, `move_forwards()` would run once straight away, instead of each time the key is pressed.
- **Keyword arguments:** writing `key=` and `fun=` makes it clear what each input is for.

---

## Project 2: Turtle Race

### How to Play

1. Type the colour of the turtle you think will win: red, orange, yellow, green, blue or purple.
2. Click *OK* and watch the race.
3. The program tells you which turtle won, and whether your bet was right.

Capital letters don't matter, so `Red` and `red` both work. If you type something that isn't one of the six colours, you're asked again. Clicking *Cancel* means no bet is placed and the race doesn't start.

### How It Works

**1. Taking the bet.** `screen.textinput()` opens a pop-up box and returns what the user types, or `None` if they click *Cancel*. A `while` loop keeps asking until the answer is a valid colour or the user cancels:

```python
while user_bet is not None and user_bet not in colours:
```

**2. Creating six turtles.** A `for` loop creates six separate turtles, gives each one a colour and a starting position, and adds it to a list:

```python
for turtle_index in range(0,6):
    new_turtle=Turtle(shape="turtle")
    new_turtle.penup()
    new_turtle.color(random_colour())
    new_turtle.goto(x=-230, y=y_positions[turtle_index])
    turtles.append(new_turtle)
```

`random_colour()` removes each colour from the list once it's been used, so no two turtles are the same colour, and the colours start in a different order every race.

**3. Running the race.** In each round, every turtle moves forward by a random distance from 0 to 10 pixels.

**4. Finding the winner.** After each round, the program looks for the turtle that's furthest ahead:

```python
leader=turtles[0]
for turtle in turtles:
    if turtle.xcor()>leader.xcor():
        leader=turtle
```

If the leader has passed the finish line at `x = 230`, the race stops and its colour is compared with the user's bet.

### Example

```
You've lost! The green turtle is the winner!
```

### Skills Learned

- **Multiple instances:** one class, `Turtle`, can create as many separate objects as the program needs.
- **State:** each turtle keeps track of its own colour and position. Moving one doesn't affect the others.
- **A list of objects:** storing the turtles in a list means one loop can control all six.
- **Coordinates:** using `goto()` to line the turtles up at the start, and `xcor()` to check how far each one has travelled.
- **Validating input:** handling capital letters, invalid colours and a cancelled bet.

---

## Reviewing and Debugging: My Process

Once both projects worked, I had the code reviewed and tested with unusual inputs, then made improvements. Most of the changes were to the Turtle Race.

### Bug 1: A race could have more than one winner

My first version checked each turtle in turn, and announced every one that had passed the finish line. If two turtles crossed in the same round, both were announced, so the user could be told that they'd won and lost the same race. In a simulation, this happened in about 1 in 10 races.

I fixed this by moving all six turtles first, finding the one furthest ahead, and only announcing that one.

### Bug 2: `Red` didn't match `red`

The bet was compared exactly as it was typed, so a capital letter meant an automatic loss. Converting the answer with `.lower()` fixed it.

### Bug 3: Fixing the input checks broke the *Cancel* button

I added a `while` loop to reject invalid colours, but it caused two new problems. `.lower()` ran after the loop, so `Red` was rejected before it could be converted. *Cancel* returns `None`, which isn't in the list of colours, so the box kept coming back and the user couldn't leave.

I fixed this by converting the answer before checking it, and by adding `user_bet is not None` to the loop. The `if user_bet:` check before `.lower()` is needed too, because `None` isn't text and `None.lower()` would crash the program.

### Improvement: Smoother drawing in the Etch-a-Sketch

I originally used `onkey()` for every key, so holding a key down didn't draw a continuous line. Changing `W` and `S` to `onkeypress()` fixed this.

---

## Files

| File | Description |
|------|-------------|
| [`Etch a Sketch Project/etch.py`](Etch%20a%20Sketch%20Project/etch.py) | The Etch-a-Sketch program |
| `Etch a Sketch Project/index.html` | Runs the Etch-a-Sketch in a web browser using Pyodide |
| [`Turtle Race Project/main.py`](Turtle%20Race%20Project/main.py) | The Turtle Race program |
| `Turtle Race Project/index.html` | Runs the Turtle Race in a web browser using Pyodide |

As in Day 18, `turtle` can't open its usual window in a web browser, so each `index.html` contains a small stand-in for it that draws on an HTML canvas. The stand-ins also handle the key presses and the betting box.

Each page fetches the Python file from its own folder and runs it unchanged. If the `.py` file changes, the browser version updates automatically.

---

## Python Concepts Used

### 1. Event Listeners

`screen.listen()` makes the window respond to the keyboard. `onkey()` and `onkeypress()` set which function runs for each key.

### 2. Higher-Order Functions

A higher-order function is one that takes another function as an input, or returns one. In Python, functions can be passed around like any other value.

### 3. Instances and State

Each object made from a class is called an instance. All six racers are instances of `Turtle`, but each has its own state, meaning its own colour and position at any moment.

### 4. Boolean Flags

`is_race_on` starts as `False`, becomes `True` once a valid bet is placed, and goes back to `False` when a turtle wins. The `while is_race_on:` loop depends on it.

### 5. `None`

`None` is Python's way of saying "there's no value here". `textinput()` returns it when the user clicks *Cancel*, which is different from an empty answer (`""`).

### 6. Finding the Largest Value with a Loop

The program starts by assuming the first turtle is the leader, then replaces it whenever it finds one further ahead. By the end of the loop, `leader` is the turtle in front.

### 7. Random Choices Without Repeats

`random.choice()` picks a colour, and `.remove()` takes it out of the list so it can't be picked again.

---

## What I Learned

Key learning outcomes include:

- How to make a program respond to the keyboard with event listeners.
- How to pass a function to another function, and why the brackets are left off.
- The difference between `onkey()` and `onkeypress()`.
- How to create several objects from one class and control them all with a loop.
- That each object keeps its own state, separate from the others.
- How to handle a cancelled input box by checking for `None`.
- That the order of steps matters when checking input: tidy it first, then check it.

The most important lesson was **that one class can create many independent objects**. The six turtles come from the same blueprint and run the same code, but each has its own colour, position and race.

---

## Future Improvements

**Etch-a-Sketch**

- **Accept capital letters:** link `W`, `A`, `S`, `D` and `C` as well, so the keys still work with Caps Lock on.
- **Add more drawing options:** use extra keys to change the pen's colour and thickness.

**Turtle Race**

- **Show the result in the window:** use `write()` to display the winner on the screen instead of in the terminal.
- **Draw a finish line:** at the moment, the finish line at `x = 230` is invisible.
- **Ignore extra spaces:** use `.strip()`, so that `"red "` is accepted too.
- **Keep score:** let the user bet on several races and track how many they win.

---

## Course Context

These projects were completed as part of Day 19 of Dr. Angela Yu's *100 Days of Code: The Complete Python Pro Bootcamp*.

Day 19 introduces event listeners, higher-order functions, and working with multiple instances of a class. The Etch-a-Sketch showed me how a program can respond to the user, and the Turtle Race showed me how several objects can share the same code while keeping their own state. The projects form part of my ongoing journey to develop my Python programming skills, strengthen my understanding of software development fundamentals, and build a portfolio of practical coding projects on GitHub.