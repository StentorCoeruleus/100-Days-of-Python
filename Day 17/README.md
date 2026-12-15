# Quiz Game: Object Oriented True or False Quiz

## Overview

Quiz Game is a text-based true or false quiz I built in Python as the project for Day 17 of Dr. Angela Yu's *100 Days of Code: The Complete Python Pro Bootcamp*.

The quiz asks 12 general knowledge questions, one at a time. The user answers `True` or `False`, is told straight away whether they were right, and sees their running score. At the end, the program shows their final score out of 12.

In my [Day 16 project](../Day%2016), I used classes that the course had already written. In Day 17, I wrote my own. The program is built from two classes: `Question`, which holds one question and its answer, and `QuizBrain`, which runs the quiz. The questions themselves are stored separately in `data.py`, so the quiz can be changed without touching any of the code that runs it.

---

## How to Use It

There are three ways to try the Quiz Game.

### Option 1: Use it in your browser (no installation)

**[Launch the Quiz Game](https://stentorcoeruleus.github.io/100-Days-of-Python/Day%2017/)**

This runs the Python code directly in your web browser using [Pyodide](https://pyodide.org/). Python takes a few seconds to load, and then the first question appears. Type your answer straight into the black terminal and press *Enter*. To play again, refresh the page.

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
cd "100-Days-of-Python/Day 17"
```
3. Run the Python script:
```bash
python main.py
```
   On macOS or Linux, you may need to type `python3 main.py` instead.
4. Type `True` or `False` for each question and press *Enter*.

All four `.py` files must stay in the same folder, because `main.py` imports the other three.

### Option 3: Run it in an online Python editor

The program is split across four files, so it needs an online editor that supports multiple files, such as [Replit](https://replit.com/). Create `main.py`, `question_model.py`, `quiz_brain.py` and `data.py`, paste in the contents of each file, and click *Run*.

---

## How to Play

| Type | What happens |
|------|-------------|
| `True` | Answers the question with True |
| `False` | Answers the question with False |

Answers aren't case-sensitive, so `true` and `TRUE` also work, and extra spaces before or after the answer are ignored. Anything else is marked as incorrect.

---

## How the Program Works

### 1. Loading the Questions

`data.py` holds the questions as a list of dictionaries, each with a `"text"` and an `"answer"`:

```python
{"text": "A slug's blood is green.", "answer": "True"}
```

### 2. Building the Question Bank

`main.py` loops through `question_data`, turns each dictionary into a `Question` object, and adds it to a list called `question_bank`:

```python
for question in question_data:
    new_question = Question(question["text"], question["answer"])
    question_bank.append(new_question)
```

### 3. Starting the Quiz

`main.py` creates one `QuizBrain` object and gives it the question bank:

```python
quiz = QuizBrain(question_bank)
```

The quiz starts with `question_number` and `score` both set to 0.

### 4. Asking Each Question

While `quiz.still_has_questions()` returns `True`, `main.py` calls `quiz.next_question()`. This picks the question at the current position, adds 1 to `question_number`, and asks the user for their answer, for example `Q1: A slug's blood is green. (True/False)`.

### 5. Checking the Answer

`check_answer()` compares the user's answer with the correct one. If they match, it prints `Correct!` and adds 1 to the score. If not, it shows the right answer. Either way, it shows the current score, for example `Your current score is 1/2`.

### 6. Finishing

Once every question has been asked, `still_has_questions()` returns `False`, the loop ends, and `main.py` prints the final score.

### Example

```
Q1: A slug's blood is green. (True/False)
true
Correct!
Your current score is 1/1

Q2: The loudest animal is the African Elephant. (True/False)
True
That's incorrect. The answer was False
Your current score is 1/2

Q3: Approximately one quarter of human bones are in the feet. (True/False)
True
Correct!
Your current score is 2/3

...

Q12: A few ounces of chocolate can kill a small dog. (True/False)
True
Correct!
Your current score is 10/12

Finish! Your final score is 10/12
```

---

## Program Flow

1. **Load:** the question dictionaries are turned into a list of `Question` objects.
2. **Check:** if there are no questions left, the program goes to step 5.
3. **Ask:** the next question is shown and the user types their answer.
4. **Mark:** the answer is checked, the score is updated and shown, and the program returns to step 2.
5. **Finish:** the final score is shown and the program ends.

---

## Files

| File | Description |
|------|-------------|
| [`main.py`](main.py) | Builds the question bank and runs the quiz loop |
| [`question_model.py`](question_model.py) | The `Question` class |
| [`quiz_brain.py`](quiz_brain.py) | The `QuizBrain` class, which asks the questions, checks the answers and keeps the score |
| [`data.py`](data.py) | The 12 questions and their answers |
| `index.html` | Runs the program in a web browser using Pyodide |

`index.html` contains a copy of all four Python files, combined into one script, with a comment marking where each file starts.

A browser can't pause Python while it waits for someone to type, so the browser version makes three small changes: `input()` is replaced by a version that waits for the user to press *Enter* in the terminal, it's called with `await input(...)`, and `next_question()` becomes `async def next_question()` so that it can wait. Everything else is the same as the `.py` files. Because the page holds its own copy of the code, `index.html` needs updating whenever one of the `.py` files changes.

---

## Classes and Objects

| Class | Attributes (what it knows) | Methods (what it can do) |
|-------|----------------------------|--------------------------|
| `Question` | `text`, `answer` | None: it just holds the data for one question |
| `QuizBrain` | `question_number`, `question_list`, `score` | `still_has_questions()`, `next_question()`, `check_answer(user_answer, correct_answer)` |

`main.py` creates 12 `Question` objects (one for each question) and one `QuizBrain` object. It never changes `score` or `question_number` directly. It only calls the quiz's methods, and the `QuizBrain` object looks after its own data.

---

## Python Concepts Used

### 1. Creating a Class

```python
class Question:
```

A class is a blueprint for making objects. Class names use *PascalCase*, with a capital letter at the start of each word, as in `QuizBrain`.

### 2. The Constructor (`__init__`)

`__init__` runs automatically whenever an object is created, and sets up its starting attributes. `Question("A slug's blood is green.", "True")` creates a question with that text and answer.

### 3. Attributes

Attributes are variables that belong to an object, set with `self`:

```python
self.text = text
self.answer = answer
```

Some attributes are passed in when the object is created, like `text` and `answer`. Others start with a fixed value, like `self.score = 0` in `QuizBrain`.

### 4. Methods

A method is a function that belongs to a class. Its first parameter is always `self`, so that it can read and change that object's attributes, as `check_answer()` does when it adds to `self.score`.

### 5. Methods Calling Other Methods

`next_question()` calls `self.check_answer()`, so the two steps of asking and marking always happen together.

### 6. A List of Objects

`question_bank` is a list of `Question` objects. Each item has its own `.text` and `.answer`, which keeps each question and its answer together.

### 7. Separating Data from Logic

The questions live in `data.py`, and the code that runs the quiz lives in `quiz_brain.py`. To use a completely different set of questions, I'd only need to change `data.py`.

### 8. Methods That Return `True` or `False`

`still_has_questions()` returns the result of a comparison, `self.question_number < len(self.question_list)`, so the `while` loop in `main.py` reads almost like English:

```python
while quiz.still_has_questions():
    quiz.next_question()
```

### 9. String Methods

`.lower()` and `.strip()` tidy the user's answer before it's compared, so small differences in how it's typed don't matter.

---

## What I Learned

Key learning outcomes include:

- How to write my own class, with a constructor, attributes and methods.
- How `self` lets each object keep track of its own data.
- Turning a list of dictionaries into a list of objects.
- Keeping data and logic in separate files, so each file has one job.
- How to keep track of progress through a list with a counter attribute.
- That module file names must use underscores, not dots.
- Cleaning user input with `.strip()` and `.lower()`.

The most important lesson was **how a class can bundle data and behaviour together**. Because the `QuizBrain` object keeps track of its own score and position, `main.py` only needs a three-line loop to run the whole quiz.

---

## Future Improvements

- **Accept short answers:** allow `t` and `f` as well as `True` and `False`.
- **Ask again for invalid answers:** at the moment, anything other than `True` or `False`, such as `yes`, is marked as wrong. The quiz could explain the valid answers and ask the question again instead.
- **Shuffle the questions:** `random.shuffle(question_bank)` would ask the questions in a different order each time.
- **Use more questions:** `data.py` could be replaced with questions from an online source, such as the Open Trivia Database, so the quiz is different each time.
- **Add a restart button to the browser version:** at the moment, the page has to be refreshed to play again.
- **Follow Python's style guide (PEP 8) more closely:** consistent spaces around `=`, `+=`, `==` and `<`, as in `question_bank = []` and `self.score += 1`.

---

## Course Context

This project was completed as part of Day 17 of Dr. Angela Yu's *100 Days of Code: The Complete Python Pro Bootcamp*.

Day 17 moves from using classes to creating them: writing a constructor with `__init__`, adding attributes and methods, and building objects from your own blueprints. Building the quiz from a `Question` model and a `QuizBrain` showed me how splitting a program into classes keeps each part simple and easy to change. The project forms part of my ongoing journey to develop my Python programming skills, strengthen my understanding of software development fundamentals, and build a portfolio of practical coding projects on GitHub.