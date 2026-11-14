# My Python Cheat Sheet 1: Sessions 1-3

<p class="sub">Name: ______________________ &nbsp;·&nbsp; Keep this next to your keyboard. Look here before you ask!</p>

<div class="card" markdown="1">

## 1. Golden rules

- Python reads your code **from top to bottom**, one line at a time.
- **Capitals matter.** `print` works. `Print` does not.
- Every `(` needs a `)`. Every `"` needs a closing `"`.
- A line that ends with **`:`** opens a block. Push the lines inside it to the right with **Tab** (4 spaces).
- **Save**, then **run**. Run often: after every 3 to 5 new lines.
- `#` starts a **comment**. Python ignores it. It is a note for humans.

</div>

<div class="card" markdown="1">

## 2. `print()`: show something

```python
print("Hello!")      # text: in quotes
print(42)            # number: no quotes
print("I am", 12)    # shows: I am 12
print()              # an empty line
```

</div>

<div class="card" markdown="1">

## 3. Variables: labelled boxes

A variable is a **box with a name on it**. You put something in it, and you use it later.

```python
name = "Sara"      # put "Sara" in the box
age = 12           # put 12 in the box
print(name, age)   # shows: Sara 12
age = age + 1      # add 1 to the box
print(age)         # shows: 13
```

- `=` means **put this in the box**.
- `print(name)` shows what is in the box. `print("name")` shows the word *name*.
- Good names: `score`, `my_name`, `lives2`.
- Bad names: `my name` (space), `2lives` (starts with a number).

Maths: `+` add &nbsp; `-` take away &nbsp; `*` times &nbsp; `/` divide

</div>

<div class="card" markdown="1">

## 4. `input()`: ask the player

```python
name = input("What is your name? ")
print("Hello", name)
```

The program **waits** until the player types and presses **Enter**. The answer goes in the box.

**Watch out!** `input()` always gives back **text** (a `str`), even when the player types a number. Use `int()` to turn it into a real number (see box 5):

```python
age = int(input("How old are you? "))
print("Next year you will be", age + 1)
```

</div>

<div class="card" markdown="1">

## 5. Data types: what kind of thing?

Every value has a **type**. The type decides what Python can do with it.

| Type | What it is | Examples |
|---|---|---|
| `int` | a whole number | `1` &nbsp; `12` &nbsp; `-3` |
| `float` | a number with a dot | `3.5` &nbsp; `0.25` |
| `str` | text (a *string*) | `"1"` &nbsp; `"Sara"` |
| `bool` | yes or no | `True` &nbsp; `False` |

**Quotes make text.** `1` is a number. `"1"` is text that looks like a number.

```python
print(1 + 1)        # shows: 2  (maths)
print("1" + "1")    # shows: 11 (glued)
print(type("1"))    # shows: <class 'str'>
```

Change the type:

| Code | Gives |
|---|---|
| `int("7")` | `7` (text to number) |
| `str(7)` | `"7"` (number to text) |
| `int("abc")` | `ValueError`: not a number! |

</div>

<div class="card" markdown="1">

## 6. Conditions: `if` / `elif` / `else`

The program **chooses a path**.

```python
age = int(input("Age: "))
if age >= 13:
    print("You are a teenager")
elif age >= 10:
    print("Almost a teenager")
else:
    print("You are a kid")
```

Python checks from the top and runs **only the first path that is true**.

| Sign | Question it asks |
|---|---|
| `==` | is it the same as? |
| `!=` | is it different from? |
| `<` &nbsp; `>` | smaller than? bigger than? |
| `<=` &nbsp; `>=` | smaller or same? bigger or same? |
| `and` | are **both** true? |
| `or` | is **at least one** true? |

**`=` puts in a box. `==` asks a question.**

</div>

<div class="card" markdown="1">

## 7. Loops: repeat

**`for`**: repeat a **known number** of times.

```python
for i in range(5):       # i = 0,1,2,3,4
    print("Hello", i)

for i in range(1, 11):   # i = 1 ... 10
    print(i)
```

**`while`**: repeat **until something changes**.

```python
password = ""
while password != "dragon":
    password = input("Password: ")
print("Welcome!")
```

- Only the lines pushed to the right are repeated.
- Stuck forever? Press the red **STOP** button (or **Ctrl + C**).

</div>

<div class="card" markdown="1">

## 8. `import`: borrow a toolbox

Python has **toolboxes** full of ready-made **tools** (called **methods**). `import` borrows a toolbox. Then you use a tool with a **dot**:

<p class="formula"><b>toolbox</b> . <b>tool</b> ( what the tool needs )</p>

```python
# borrow the dice toolbox
import random

# a number from 1 to 6
dice = random.randint(1, 6)
print("You rolled", dice)

# pick one thing from a list
pet = random.choice(["cat", "dog"])
```

- Put `import` at the **top** of your file.
- `import pygame` borrows the **game toolbox**. It has tools for windows, drawing, the mouse and the keyboard.

</div>

<div class="card" markdown="1">

## 9. Everything together: Guess the Number

```python
import random

# the computer picks a secret number
secret = random.randint(1, 20)
tries = 0
found = False
# keep going until the player finds it
while found == False:
    guess = int(input("Your guess: "))
    tries = tries + 1
    if guess == secret:
        found = True
        print("YES! Tries:", tries)
    elif guess < secret:
        print("Too low. Try higher!")
    else:
        print("Too high. Try lower!")
```

</div>
<div class="card" markdown="1">

## 10. My first game window (pygame)

```python
import pygame

pygame.init()          # switch it on
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("My Game")
clock = pygame.time.Clock()

running = True
# the GAME LOOP: repeats again and again
while running:
    # 1. CHECK: what did the player do?
    for event in pygame.event.get():
        # clicked the X?
        if event.type == pygame.QUIT:
            running = False

    # 2. DRAW: paint the picture
    screen.fill((10, 10, 40))
    pygame.display.flip()   # show it
    clock.tick(60)          # 60 per second

pygame.quit()
```

- The window is **800 wide** and **600 tall**. `(0, 0)` is the **top-left** corner.
- A colour is 3 numbers from 0 to 255: `(255, 0, 0)` red, `(0, 255, 0)` green, `(0, 0, 255)` blue, `(0, 0, 0)` black, `(255, 255, 255)` white.

</div>

<div class="card" markdown="1">

## 11. Red text? Read the LAST line

1. Read the **last line** of the red text. It names the problem.
2. Find the **line number** (`line 4`). Look at that line and the one above it.

| Error | It usually means |
|---|---|
| `SyntaxError` | a missing `"` `)` or `:` |
| `NameError` | a typo or a capital letter: `Print`, `nme` |
| `IndentationError` | the spaces at the start of a line are wrong |
| `TypeError` | a `str` and an `int` mixed: use `int()` |
| `ValueError` | `int()` got letters, like `int("abc")` |
| `ModuleNotFoundError` | the toolbox is not installed |

</div>
