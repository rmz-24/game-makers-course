# Session 2: Build a Real Game 🎮

**Time:** 2 h · **Answer file:** `code/s02_guess_the_number.py`  
**For a class that already met:** variables · loops · conditions · `input()` · output  
**New ideas (3):** `int()` (text vs numbers) · `random` · `while` loops in a real game  

## 🎯 Mission
Last week you learned the tools. Today you **use all of them at once** to build your first real game: **Guess the Number**. The computer picks a secret number and the player hunts for it.

## 🧰 Before class
- 20 index cards numbered 1-20 (for the human version of the game).
- Two index cards: write `7` on one and `3` on the other.
- A bell or a clap-signal.
- `code/s02_password_demo.py` (the password example from Session 1) ready to run as the warm-up.

## ⏱️ Plan

| Min | Block |
|---|---|
| 0-10 | Warm-up quiz: "what is a variable? a loop? a condition?" Run the password program together. |
| 10-25 | **Unplugged: Human Guess the Number** + **Text vs Number cards** |
| 25-45 | Build 1: `int()` and the text trap |
| 45-55 | Break |
| 55-85 | Build 2: `random` + `while`, the full game |
| 85-105 | Make it yours |
| 105-115 | Break it on purpose |
| 115-120 | Show me |

## 🧠 Unplugged

**Human Guess the Number (10 min).** One child picks a secret card from 1-20 without showing it. The class guesses, and the child answers *too low* or *too high*. Count the guesses. Then ask: **"What did the child do every round?"** → compare, say low or high, count. That is exactly the program we are about to write.

**Text vs Number cards (5 min).** Lay the cards `7` and `3` side by side. "As **text**, 7 next to 3 is `73` (they just stick together). As **numbers**, 7 + 3 is `10`." `input()` always hands back *text cards*. `int()` turns them into real numbers.

## 🛠️ Guided build

New file `guess_the_number.py`.

### Step 1: the number trap 🪤
```python
guess_text = input("Pick a number: ")
guess = int(guess_text)
print("Your number plus one is", guess + 1)
```
**Experiment first:** change the last line to use `guess_text + 1` instead of `guess + 1`. Read the red text: `TypeError`. Python can't add a number to text. Then put `guess` back.

### Step 2: random
```python
import random
secret = random.randint(1, 20)
print("DEBUG: the secret is", secret)
```
`import random` loads the "dice toolbox". Run it three times: the number is different each time. (The DEBUG line is a cheat for testing. We delete it at the end.)

### Step 3: one guess, one decision
```python
guess = int(input("Your guess: "))

if guess == secret:
    print("YES! You got it!")
elif guess < secret:
    print("Too low. Try higher!")
else:
    print("Too high. Try lower!")
```
- `==` (two equals) **asks** "are these the same?". `=` (one equals) **puts** into a box.
- Python runs **only the first path that is true**.

You only get one guess. How do we let the player keep going? 👉 a loop.

### Step 4: `while` loops, the full game
```python
tries = 0
found = False

while found == False:
    guess = int(input("Your guess: "))
    tries = tries + 1

    if guess == secret:
        found = True
        print("YES! You got it in", tries, "tries!")
    elif guess < secret:
        print("Too low. Try higher!")
    else:
        print("Too high. Try lower!")

print("Thanks for playing!")
```
Walk through it with the human game: *every round*, ask, count, compare. `found` is the **switch**: the loop runs until we flip it to `True`.

> 🎮 `while` loops are the secret heartbeat of every game ever made. Soon you meet *the game loop*.

### Step 5: finish
Delete the DEBUG line. Compare with `code/s02_guess_the_number.py`.

## 🌟 Make it yours
- ⭐ Change the range to 1-100. Change the messages.
- ⭐⭐ Add `print("You have", 7 - tries, "tries left")`.
- ⭐⭐⭐ End the game after 7 tries even if the player hasn't found it. (Hint: `while found == False and tries < 7:`.) Then add a message for running out of tries. Or ask "Play again?" at the end.

## 💥 Break it on purpose
| Break it | What happens | The lesson |
|---|---|---|
| Type `abc` as a guess | `ValueError: invalid literal for int()` | Text that isn't a number can't become one. Players can break your program. (Don't fix it today.) |
| Delete `tries = tries + 1` | Tries never counts | Boxes only change if you change them |
| Delete `found = True` | The game never ends! (**Stop** button in Thonny, or Ctrl+C) | An infinite loop: nothing makes it stop |
| Indent `print("Thanks")` under the loop | It prints every round | Indent decides what repeats |
| Remove a `:` after `while` or `if` | `SyntaxError: expected ':'` | The colon matters |

## ✅ Show me
- [ ] Runs the game and finds the number.
- [ ] Can explain: "What does `int()` do, and why do we need it?"
- [ ] Can say in one sentence each: `for` = a known number of times; `while` = until something changes.
- [ ] Can point at the colon and the indent in the `while` and the `if`.

## 🧑‍🏫 Teacher notes
- **Keep everyone on board:** `while` is the hardest idea so far. Act it out again ("keep asking until...") before typing, and add `print(tries)` inside the loop so kids can *see* it repeat.
- **Pacing:** if the full game isn't done by minute 85, skip Step 3 as a separate run and go straight to Step 4. If it is done early, move to "Make it yours" and let fast kids add tries limits.
- **Stretch (for anyone ahead):** make the computer guess *your* number. Why is "always guess the middle" the best strategy? Or add a quiz round before the game with `input()` and `if`.
- **Common stumbles:** forgetting `int`, `if x = 5`, mixing tabs and spaces, infinite loops (teach the Stop button *now*), indentation after the `while` line.
- **Next session:** Session 3, Your First Window. Run `code/s03_my_first_window.py` and check the window opens on every machine.

## 📇 Cheat card
```
answer = input("question? ")     ask; the answer is TEXT
number = int(answer)             make it a real number
import random
random.randint(1, 20)            a random whole number from 1 to 20
if a == b: ... elif a < b: ... else: ...     choose ONE path
while something:                 repeat UNTIL something changes
=  put in the box        ==  are they the same?
Stuck forever? Press the red STOP button.
```
