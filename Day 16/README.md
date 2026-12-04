# Coffee Machine (OOP): Object Oriented Python Vending Machine

## Overview

Coffee Machine (OOP) is a text-based program I built in Python as the project for Day 16 of Dr. Angela Yu's *100 Days of Code: The Complete Python Pro Bootcamp*.

It simulates the same coffee vending machine as my [Day 15 project](../Day%2015/Coffee%20Machine%20Project). The user orders an espresso, latte or cappuccino, inserts coins to pay, and receives their drink and any change. The machine keeps track of its water, milk and coffee, refuses orders it doesn't have enough ingredients for, and stores the money it has taken. A hidden `report` command shows what's left, and `off` switches the machine off.

The difference is how it's built. In Day 15, I wrote the whole machine as functions and dictionaries in one file. In Day 16, the machine is made of objects. The course provided three ready-made classes, `Menu`, `CoffeeMaker` and `MoneyMachine`, each in its own module, along with their documentation. My job was to write `main.py`, which creates the objects and uses their methods to run the machine, without changing any of the classes. This was my first project using Object Oriented Programming (OOP).

---

## How to Use It

There are three ways to try the Coffee Machine.

### Option 1: Use it in your browser (no installation)

**[Launch the Coffee Machine](https://stentorcoeruleus.github.io/100-Days-of-Python/Day%2016/)**

This runs the Python code directly in your web browser using [Pyodide](https://pyodide.org/). Python takes a few seconds to load. Click **Start machine**, then type your answer straight into the black terminal and press *Enter*. Type `off` to switch the machine off, then click **Restart machine** to start again with a fully stocked machine.

The page works in any modern browser, including Chrome, Edge, Firefox and Safari.

### Option 2: Run it on your computer with Python 3

**Requirements**

- **Python 3.6 or newer**. You can download it from [python.org](https://www.python.org/downloads/). On Windows, tick **"Add Python to PATH"** during installation.
- A terminal, command prompt, or Python-compatible IDE (e.g. PyCharm, VS Code or IDLE)

No external libraries are required.

**Installation and Execution**

1. Download the project files in one of two ways:
   - **Download ZIP:** on the repository's main page, click the green Code button, then Download ZIP, and extract the folder.
   - **Clone the repository** using Git:
```bash
git clone https://github.com/StentorCoeruleus/100-Days-of-Python.git
```
2. Open a terminal in the project folder:
```bash
cd "100-Days-of-Python/Day 16"
```
3. Run the Python script:
```bash
python main.py
```
   On macOS or Linux, you may need to type `python3 main.py` instead.
4. Type the name of a drink, then follow the on-screen prompts.

All four `.py` files must stay in the same folder, because `main.py` imports the other three.

### Option 3: Run it in an online Python editor

The program is split across four files, so it needs an online editor that supports multiple files, such as [Replit](https://replit.com/). Create `main.py`, `menu.py`, `coffee_maker.py` and `money_machine.py`, paste in the contents of each file, and click *Run*.

---

## The Menu

| Drink | Water | Milk | Coffee | Price |
|-------|-------|------|--------|-------|
| Latte | 200ml | 150ml | 24g | $2.50 |
| Espresso | 50ml | 0ml | 18g | $1.50 |
| Cappuccino | 250ml | 50ml | 24g | $3.00 |

The machine starts with 300ml of water, 200ml of milk and 100g of coffee, and $0.

It accepts four US coins:

| Coin | Value |
|------|-------|
| Quarter | $0.25 |
| Dime | $0.10 |
| Nickel | $0.05 |
| Penny | $0.01 |

---

## Commands

| Type | What happens |
|------|-------------|
| `latte`, `espresso` or `cappuccino` | Orders that drink |
| `report` | Shows the remaining water, milk and coffee, and the money taken |
| `off` | Switches the machine off |

Commands aren't case-sensitive, so `Latte` and `LATTE` also work. Anything else shows `Sorry that item is not available.` and asks again.

---

## How the Program Works

### 1. Taking an Order

The machine asks what the user would like, listing the drinks from the `Menu` object. `report` and `off` are handled first. Anything else is passed to `menu.find_drink()`.

### 2. Finding the Drink

`find_drink()` searches the menu and returns a `MenuItem` object for that drink. If the drink isn't on the menu, it prints an error and returns `None`, so `main.py` checks `if drink:` before going any further.

### 3. Checking the Resources

`coffee_maker.is_resource_sufficient(drink)` compares the drink's ingredients with what the machine has. If something is running low, it names the ingredient, for example `Sorry there is not enough water.`, and the machine goes back to the start without asking for money.

### 4. Taking Payment

`money_machine.make_payment(drink.cost)` asks how many quarters, dimes, nickels and pennies are being inserted.

- **Not enough money:** the money is refunded and no drink is made.
- **Enough money:** the change is shown, the price is added to the machine's profit, and the payment is accepted.

### 5. Making the Coffee

Only once the payment is accepted does `coffee_maker.make_coffee(drink)` deduct the ingredients and serve the drink: `Here is your latte ☕️. Enjoy!`

### Example

```
What would you like? (latte/espresso/cappuccino/)
latte
Please insert coins.
How many quarters?: 10
How many dimes?: 0
How many nickles?: 0
How many pennies?: 0
Here is $0.0 in change.
Here is your latte ☕️. Enjoy!
What would you like? (latte/espresso/cappuccino/)
mocha
Sorry that item is not available.
What would you like? (latte/espresso/cappuccino/)
espresso
Please insert coins.
How many quarters?: 1
How many dimes?: 0
How many nickles?: 0
How many pennies?: 0
Sorry that's not enough money. Money refunded.
What would you like? (latte/espresso/cappuccino/)
cappuccino
Sorry there is not enough water.
What would you like? (latte/espresso/cappuccino/)
report
Water: 100ml
Milk: 50ml
Coffee: 76g
Money: $2.5
What would you like? (latte/espresso/cappuccino/)
off
```

---

## Program Flow

1. **Ask:** the machine asks what the user would like.
2. **Report or off:** `report` prints the resources and profit and returns to step 1; `off` ends the program.
3. **Find the drink:** if the drink isn't on the menu, an error is shown and the machine returns to step 1.
4. **Check resources:** if any ingredient is short, the user is told which one, and the machine returns to step 1.
5. **Take payment:** the user enters their coins. If they haven't paid enough, the money is refunded and the machine returns to step 1.
6. **Make coffee:** the ingredients are deducted, the drink is served, and the machine returns to step 1.

The Boolean flag `machine_on` keeps the main loop running until the user types `off`.

---

## Files

| File | Description |
|------|-------------|
| [`main.py`](main.py) | My code: creates the three objects and runs the main loop |
| [`menu.py`](menu.py) | The `MenuItem` and `Menu` classes (provided by the course) |
| [`coffee_maker.py`](coffee_maker.py) | The `CoffeeMaker` class (provided by the course) |
| [`money_machine.py`](money_machine.py) | The `MoneyMachine` class (provided by the course) |
| `index.html` | Runs the program in a web browser using Pyodide |

`index.html` contains a copy of all four Python files. When the page loads, it saves the three modules as real `.py` files inside Pyodide, so `main.py` imports them exactly as it does on a computer.

A browser can't pause Python while it waits for someone to type, so the page rewrites the code as it loads: `input()`, and every function that calls it (here, `process_coins()` and `make_payment()`), becomes a version that waits for the user to press *Enter*. The Python code in the page stays exactly as written. Because the page holds its own copy of the code, `index.html` needs updating whenever one of the `.py` files changes.

---

## Classes and Objects

`main.py` creates one object from each class:

```python
coffee_maker = CoffeeMaker()
menu = Menu()
money_machine = MoneyMachine()
```

| Class | Attributes (what it knows) | Methods (what it can do) |
|-------|----------------------------|--------------------------|
| `MenuItem` | `name`, `cost`, `ingredients` | None: it just holds the data for one drink |
| `Menu` | `menu`, a list of `MenuItem` objects | `get_items()` returns the drink names; `find_drink(order_name)` returns a `MenuItem` or `None` |
| `CoffeeMaker` | `resources`: water, milk and coffee | `report()`, `is_resource_sufficient(drink)`, `make_coffee(order)` |
| `MoneyMachine` | `profit`, `money_received`, plus the class attributes `CURRENCY` and `COIN_VALUES` | `report()`, `process_coins()`, `make_payment(cost)` |

`main.py` never changes `resources` or `profit` directly. It only asks the objects to do things, and each object looks after its own data.

---

## Questions I Worked Through

The code worked first time, so instead of fixing bugs, I spent this project making sure I understood why it works.

### Why don't I need to import `MenuItem`?

`main.py` uses `MenuItem` objects (every drink is one), but it only imports `Menu`, `CoffeeMaker` and `MoneyMachine`. I thought I'd need to import `MenuItem` too.

An import puts a **name** into a file so that you can type it. `main.py` never types `MenuItem`: the `Menu` class creates the `MenuItem` objects inside `menu.py`, where the class is defined, and `find_drink()` hands one back. Once an object exists, its attributes, such as `drink.cost` and `drink.ingredients`, can be used anywhere, whether or not its class has been imported.

I'd only need `from menu import MenuItem` if `main.py` used the class name itself, for example to create a new drink with `MenuItem(...)` or check a type with `isinstance(drink, MenuItem)`.

### What happens when a drink isn't on the menu?

`find_drink()` doesn't return anything if it doesn't find a match, so it returns `None`. If I'd passed `None` on to `is_resource_sufficient()`, the program would have crashed when it tried to read `None.ingredients`. Checking `if drink:` first prevents this, because `None` counts as `False`.

### Testing every path

I traced every route through the program: a valid order, a drink that isn't on the menu, too few ingredients, too little money, `report` and `off`. In each case, money is only taken once the ingredients have been checked, and ingredients are only used once the payment is accepted.

---

## Python Concepts Used

### 1. Classes and Objects

A **class** is a blueprint, and an **object** is something built from it. `CoffeeMaker` is the blueprint; `coffee_maker = CoffeeMaker()` builds an actual machine. Many objects could be built from one class, each with its own data.

### 2. Attributes and Methods

An *attribute* is a variable that belongs to an object, and a *method* is a function that belongs to an object. Both are reached with a dot:

```python
drink.cost                  # attribute
coffee_maker.report()       # method
```

### 3. The Constructor (`__init__`)

`__init__` runs automatically when an object is created and sets up its starting attributes. This is why every new `CoffeeMaker` starts with 300ml of water, 200ml of milk and 100g of coffee.

### 4. `self`

Inside a class, `self` means "this particular object". `self.resources` is the resources of the machine the method was called on.

### 5. Class Attributes

`CURRENCY` and `COIN_VALUES` in `MoneyMachine` are defined in the class itself rather than in `__init__`, so they're shared by every `MoneyMachine` object. They're written in capitals because they're constants that shouldn't change.

### 6. Importing Classes from Modules

```python
from menu import Menu
```

This imports just the `Menu` class from `menu.py`, so it can be used by name. It's the same style I used for `from game_data import data` in my Day 14 project.

### 7. Objects Inside Objects

A `Menu` object holds a list of `MenuItem` objects. Methods can also take objects as inputs, as `is_resource_sufficient(drink)` and `make_coffee(drink)` both receive a `MenuItem`.

### 8. `None` and Truthiness

A function with no `return` statement returns `None`, and `None` counts as `False` in an `if` statement. This is how `if drink:` skips the rest of the order when a drink isn't found.

### 9. Methods That Return `True` or `False`

`is_resource_sufficient()` and `make_payment()` return a Boolean, so `main.py` can decide what happens next, just as `check_resources()` and `check_money()` did in Day 15.

### 10. Reading Documentation

The course gave me documentation for each class instead of its code. I had to work out what each method needed and what it returned, for example that `make_payment()` needs the price, not the drink. This is how programmers use code written by other people.

---

## What I Learned

Key learning outcomes include:

- The difference between a class (the blueprint) and an object (something built from it).
- Using attributes and methods with dot notation.
- How `__init__` and `self` set up and look after each object's own data.
- That you only import a name when your own file needs to type it.
- That a function with no `return` gives `None`, and how to check for it.
- Splitting a program into modules, so each file has one job.
- Using code someone else wrote by reading its documentation, without needing to change it.

The most important lesson was **how much shorter `main.py` became**. My Day 15 version needed nested dictionaries and five functions. With the work split into objects, `main.py` only has to decide what happens and in what order, and each object takes care of its own job.

---

## Future Improvements

- **Combine the checks in `main.py`:** the `enough_resources` and `enough_money` variables are only used once each, so the checks could go straight into one `if` statement:
```python
drink = menu.find_drink(opening)
if drink:
    if coffee_maker.is_resource_sufficient(drink) and money_machine.make_payment(drink.cost):
        coffee_maker.make_coffee(drink)
```
  This behaves exactly the same, because `and` **short-circuits**: if there aren't enough ingredients, Python never calls `make_payment()`, so the user still isn't asked for coins.
- **Handle invalid coin input:** typing a word such as `ten` when asked for coins crashes the program with a `ValueError`. This is in the provided `MoneyMachine` class, but `try` and `except` would fix it, as in my Day 15 project.
- **Format money with `:.2f`:** the machine shows `$0.0` and `$2.5` instead of `$0.00` and `$2.50`.
- **Ignore extra spaces:** adding `.strip()` to the input would accept ` latte` with a stray space.
- **Remove the trailing slash in the prompt:** `get_items()` produces `latte/espresso/cappuccino/`. `"/".join(...)` would only put slashes between the names.
- **Follow Python's style guide (PEP 8) more closely:** consistent spaces around `=` and `==`, as in `machine_on = True`.

---

## Course Context

This project was completed as part of Day 16 of Dr. Angela Yu's *100 Days of Code: The Complete Python Pro Bootcamp*.

Day 16 introduces Object Oriented Programming: classes, objects, attributes and methods, and how to use classes written by someone else by reading their documentation. Rebuilding the Day 15 Coffee Machine with objects showed me how OOP makes a program easier to organise and read. The project forms part of my ongoing journey to develop my Python programming skills, strengthen my understanding of software development fundamentals, and build a portfolio of practical coding projects on GitHub.