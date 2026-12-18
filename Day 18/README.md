# Hirst Painting: Turtle Graphics Spot Painting

## Overview

Hirst Painting is a graphical program I built in Python as the project for Day 18 of Dr. Angela Yu's *100 Days of Code: The Complete Python Pro Bootcamp*.

It paints a 10 by 10 grid of coloured spots in the style of Damien Hirst's famous spot paintings. Each of the 100 spots is 20 pixels wide, sits 50 pixels from its neighbours, and is given a random colour from a palette of 26 colours. Because the colours are chosen at random, every painting is different.

The palette wasn't chosen by hand. I used a Python package called **colorgram** to extract the main colours from a photo of a real Hirst painting, turned them into a list of RGB tuples, and then used that list to colour the spots. This was my first project using Python's `turtle` module for graphics, and my first time installing and using a package from outside Python's standard library.

---

## How to Use It

There are two ways to try the Hirst Painting.

### Option 1: Use it in your browser (no installation)

**[Launch the Hirst Painting](https://stentorcoeruleus.github.io/100-Days-of-Python/Day%2018/)**

This runs the Python code directly in your web browser using [Pyodide](https://pyodide.org/). Python takes a few seconds to load, and then the painting appears spot by spot. Click **Paint again** to create a new painting with a different random set of colours.

The page works in any modern browser, including Chrome, Edge, Firefox and Safari.

### Option 2: Run it on your computer with Python 3

**Requirements**

- **Python 3.6 or newer**. You can download it from [python.org](https://www.python.org/downloads/). On Windows, tick **"Add Python to PATH"** during installation.
- A terminal, command prompt, or Python-compatible IDE (e.g. PyCharm, VS Code or IDLE)

No external libraries are needed to run the painting. `turtle` and `random` are both part of Python's standard library. On some Linux systems, `turtle` needs Tkinter, which you can install with `sudo apt install python3-tk`.

**Installation and Execution**

1. Download the project files in one of two ways:
   - **Download ZIP:** on the repository's main page, click the green Code button, then Download ZIP, and extract the folder.
   - **Clone the repository** using Git:
```bash
git clone https://github.com/StentorCoeruleus/100-Days-of-Python.git
```
2. Open a terminal in the project folder:
```bash
cd "100-Days-of-Python/Day 18"
```
3. Run the Python script:
```bash
python main.py
```
   On macOS or Linux, you may need to type `python3 main.py` instead.
4. A window opens and the turtle paints the grid. Click anywhere in the window to close it.

---

## Extracting the Colours with colorgram

The colours in the painting come from a real Hirst spot painting. I didn't pick them myself. The code I used to extract them is kept in `main.py` as comments, so the process is on record.

### 1. Installing the Package

[colorgram](https://pypi.org/project/colorgram.py/) isn't part of Python's standard library, so I installed it with pip. On PyPI, the package is called `colorgram.py`, but it's imported as `colorgram`:

```bash
pip install colorgram.py
```

### 2. Extracting the Colours

`colorgram.extract()` takes an image file and the number of colours to find, and returns a list of `Color` objects, starting with the most common colour:

```python
import colorgram

colour_extract = colorgram.extract('image.jpg', 30)
```

### 3. Converting Them to RGB Tuples

Each `Color` object has an `.rgb` attribute, which holds the red, green and blue values as `.r`, `.g` and `.b`. I looped through the colours, built a tuple from each one, and added it to a list:

```python
rgb_tuplets = []

for colour in colour_extract:
    r = colour.rgb.r
    g = colour.rgb.g
    b = colour.rgb.b
    rgb = (r, g, b)
    rgb_tuplets.append(rgb)

print(rgb_tuplets)
```

### 4. Saving the Palette

I printed the list, removed the near-white shades that came from the painting's background rather than its spots, and pasted the remaining 26 colours straight into `main.py`:

```python
rgb_tuplets = [(208, 160, 82), (54, 89, 131), (146, 91, 40), ...]
```

Once the colours were saved in the code, the extraction code wasn't needed any more, so I commented it out. This means the program doesn't need colorgram or the image file to run, which is why neither is included in this repository.

---

## How the Program Works

### 1. Setting Up the Turtle and Screen

`main.py` creates a `Turtle` object called `tim` and a `Screen` object. `screen.colormode(255)` tells turtle to accept colours as RGB values from 0 to 255, which is the format colorgram produces. Without it, turtle expects values from 0 to 1.

`tim` is given the `"turtle"` shape and the colour `"azure4"`, and `tim.speed(0)` makes it draw as fast as possible.

### 2. Moving to the Starting Position

The pen is lifted with `tim.penup()`, so that moving the turtle doesn't draw lines between the spots. `tim` then moves to the starting point, `(-275, 225)`, near the top-left corner of the screen. The coordinates `(0, 0)` are the centre of the screen.

### 3. Painting a Row

`line()` paints one row. Ten times, it moves `tim` forward 50 pixels and paints a 20-pixel spot in a random colour:

```python
tim.forward(50)
tim.dot(20, random.choice(rgb_tuplets))
```

`dot()` paints the spot whether the pen is up or down, so the pen can stay up the whole time. At the end of the row, `tim` jumps back to the left-hand side, 50 pixels lower:

```python
tim.goto(start_x, tim.ycor() - 50)
```

### 4. Painting the Grid

`square()` calls `line()` ten times to paint ten rows, then hides the turtle with `tim.hideturtle()`, so only the painting is left.

The turtle moves 50 pixels before painting each spot, so the first spot lands at `x = -225`. The spots run from -225 to 225 in both directions, which keeps the whole painting centred on the screen.

### 5. Closing the Window

`screen.exitonclick()` keeps the window open until the user clicks on it.

---

## Program Flow

1. **Set up:** create the turtle and the screen, switch to 255 colour mode, and move to the starting position with the pen up.
2. **Paint a row:** move forward 50 pixels and paint a random-coloured spot, ten times.
3. **Next row:** jump back to the left-hand side, 50 pixels lower.
4. **Repeat:** paint ten rows in total.
5. **Finish:** hide the turtle and wait for a click to close the window.

---

## Files

| File | Description |
|------|-------------|
| [`main.py`](main.py) | The painting program, including the colour extraction code as comments |
| `index.html` | Runs the program in a web browser using Pyodide |

Python's `turtle` module draws in a desktop window using Tkinter, which isn't available in a web browser. So `index.html` contains a small stand-in for `turtle`. It records each move, turn and spot that the program makes, then replays them on an HTML canvas.

Unlike my earlier browser versions, `index.html` doesn't hold its own copy of the code. When the page loads, it fetches `main.py` from this folder and runs it unchanged. If `main.py` changes, the browser version updates automatically.

---

## Python Concepts Used

### 1. The `turtle` Module

`turtle` is a graphics module in Python's standard library. A `Turtle` object moves around the screen like a pen, and the `Screen` object is the window it draws in.

### 2. Importing Classes from a Module

```python
from turtle import Turtle, Screen
```

This imports just the `Turtle` and `Screen` classes, so they can be used by name, in the same way as `from menu import Menu` in my Day 16 project.

### 3. Turtle Coordinates

The screen works like a graph, with `(0, 0)` in the centre. `goto()` moves to an exact position, `forward()` moves in the direction the turtle is facing, and `ycor()` gives its current height.

### 4. RGB Colours and `colormode`

An RGB colour is a tuple of three numbers, one each for red, green and blue. `screen.colormode(255)` switches turtle to the 0 to 255 scale, so tuples like `(208, 160, 82)` can be used directly.

### 5. Installing and Using a Package

colorgram is a package written by another developer and installed with pip. Reading its documentation showed me that `extract()` returns `Color` objects, and that the RGB values are reached through `colour.rgb.r`, `.g` and `.b`.

### 6. Tuples

Each colour is stored as a tuple: a fixed group of values in round brackets. Tuples can't be changed after they're created, which suits a colour that should stay the same.

### 7. `random.choice()`

`random.choice(rgb_tuplets)` picks one colour from the list at random, so every spot is a surprise.

### 8. Nested Loops Through Functions

`square()` loops ten times, and each time it calls `line()`, which loops ten times itself. Splitting the two loops into separate functions makes each one short and easy to read.

### 9. The Underscore as a Loop Variable

`for _ in range(10):` uses `_` as the loop variable, a Python convention that means "I don't need this value". The loop just needs to run ten times.

---

## What I Learned

Key learning outcomes include:

- How to draw graphics with the `turtle` module, using `Turtle` and `Screen` objects.
- How turtle's coordinate system works, and how to centre a drawing on the screen.
- How to install a package with pip, and that a package's install name can differ from its import name.
- How to read an unfamiliar package's documentation to work out what it returns.
- How to represent colours as RGB tuples, and why `colormode(255)` is needed.
- Using `random.choice()` to pick from a list.
- That a one-off job, like extracting colours, can be run once and its result saved in the code, so the finished program needs fewer dependencies.

The most important lesson was **how to use other people's code to save myself work**. Instead of matching 26 colours by eye, a few lines of colorgram code pulled them straight out of the original painting, accurately and in seconds.

---

## Course Context

This project was completed as part of Day 18 of Dr. Angela Yu's 100 Days of Code: The Complete Python Pro Bootcamp.

Day 18 introduces graphical programming with Python's `turtle` module, along with tuples, RGB colours, and installing external packages. Building the Hirst Painting brought these together into a program that turns a real artwork's colours into a new, randomly generated painting. The project forms part of my ongoing journey to develop my Python programming skills, strengthen my understanding of software development fundamentals, and build a portfolio of practical coding projects on GitHub.