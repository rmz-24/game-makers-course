# Session 2: Ask & Decide 🤔

**Time:** 2 h · **Answer file:** `code/s02_rocket_quiz.py`
**New ideas (3):** `input()` · `int()` (text vs numbers) · `if / elif / else`

## 🎯 Mission
Make the computer **ask** a question and **choose** what to do with the answer. You'll build a Rocket Ride quiz.

## 🧰 Before class
- Masking tape (for the floor flowchart). Index cards: write `7` on one and `3` on another.
- Two big signs: **YES** and **NO**.

## ⏱️ Plan

| Min | Block |
|---|---|
| 0-10 | Warm-up: run last week's card. Show-me: "what is a variable?" |
| 10-25 | **Unplugged: Human Flowchart** + **Text vs Number cards** |
| 25-45 | Build 1: `input()` and the trap of `int()` |
| 45-55 | Break |
| 55-85 | Build 2: `if / elif / else` |
| 85-105 | Make it yours |
| 105-115 | Break it on purpose |
| 115-120 | Show me |

## 🧠 Unplugged

**Human flowchart (10 min).** Tape a big path on the floor that forks twice. Ask one child to walk it: at the fork a teacher asks *"Are you taller than 140 cm?"* YES → go left. NO → go right. At the next fork: *"Do you like pizza?"* This **is** `if / else`: the computer asks a question that is either True or False, then walks one path.

**Text vs Number cards (5 min).** Lay the cards `7` and `3` side by side. "As **text**, 7 next to 3 is `73` (they just stick together). As **numbers**, 7 + 3 is `10`." `input()` always hands back *text cards*. `int()` turns them into real numbers.

## 🛠️ Guided build

New file `rocket_quiz.py`.

### Step 1: ask
```python
name = input("What is your name? ")
print("Welcome to the Rocket Ride,", name)
```
▶ The program stops and waits. What the player types goes into `name`.

### Step 2: the number trap 🪤
```python
height_text = input("How tall are you in cm? ")
height = int(height_text)
print("If you grow 1 cm you will be", height + 1, "cm tall")
```
**Experiment first:** change the last line to use `height_text + 1` instead of `height + 1`. Read the red text: `TypeError`. Python can't add a number to text. Then put `height` back.

### Step 3: decide
```python
if height >= 140:
    print("You can ride the BIG rocket!")
elif height >= 100:
    print("You can ride the MEDIUM rocket!")
else:
    print("You can ride the baby rocket. Zoom!")
```
- The **colon** `:` ends the question line.
- The **4 spaces** (indent) mark what belongs inside the choice. Use the Tab key.
- Python checks top to bottom and runs **only the first path that is true**.

### Step 4: a quiz question
```python
score = 0
answer = input("What is 6 x 7? ")
if answer == "42":
    print("Correct! +1 point")
    score = score + 1
else:
    print("Not quite. It is 42.")
print("Your score:", score)
```
`==` (two equals) **asks** "are these the same?". `=` (one equals) **puts** into a box.

## 🌟 Make it yours
- ⭐ Change the heights, the rocket names, and the quiz question.
- ⭐⭐ Add two more quiz questions. Show the final score out of 3.
- ⭐⭐⭐ Add `if score == 3: print("Perfect!")` and a different message for 0 points. Can you make the quiz say "You passed!" only if score is at least 2?

## 💥 Break it on purpose
| Break it | What happens | The lesson |
|---|---|---|
| Type `abc` when asked for height | `ValueError: invalid literal for int()` | Text that isn't a number can't become one (we'll fix this later) |
| Remove a `:` after `if` | `SyntaxError: expected ':'` | The colon matters |
| Use `=` instead of `==` in the quiz | `SyntaxError` | One `=` puts, two `==` asks |
| Un-indent a line under `if` | it runs every time! | Indent = "belongs inside" |

## ✅ Show me
- [ ] Their quiz runs with ≥ 2 questions.
- [ ] Can explain: "What does `int()` do, and why do we need it?"
- [ ] Can point at the colon and the indent in an `if`.

## 🧑‍🏫 Teacher notes
- **Keep everyone on board:** if `elif` causes confusion, build the quiz with `if/else` first and add `elif` as the ⭐⭐ step. Let them change the questions and answers to their own topic.
- **Stretch (for anyone ahead):** preview `and` / `or`: `if height >= 100 and age >= 8:`. Ask about `.lower()` so "Yes" and "yes" both work.
- **Likely mistakes:** forgetting `int`, indenting with spaces + tabs mix, `if x = 5`.
- The ValueError on `abc` is a **gift**: it creates the perfect "read the red text" moment. Don't fix it today.

## 📇 Cheat card
```
answer = input("question? ")     ask; the answer is TEXT
number = int(answer)             make it a real number
if a >= b:   ...  elif ...:  ...  else:  ...      choose ONE path
=  put in the box        ==  are they the same?
```
