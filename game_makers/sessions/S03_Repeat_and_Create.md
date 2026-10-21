# Session 3: Repeat & Create 🔁

**Time:** 2 h · **Answer file:** `code/s03_guess_the_number.py`
**New ideas (3):** `for` loops · `while` loops · `random`

## 🎯 Mission
Make the computer repeat things without you typing them 100 times, and build your first real game: **Guess the Number**.

## 🧰 Before class
- 20 index cards numbered 1-20 (for the human version of the game).
- A bell or a clap-signal.

## ⏱️ Plan

| Min | Block |
|---|---|
| 0-10 | Warm-up: show the Rocket Quiz. "Which line makes the choice?" |
| 10-25 | **Unplugged: loops & the human Guess game** |
| 25-45 | Build 1: `for` |
| 45-55 | Break |
| 55-85 | Build 2: `random` + `while`, the full game |
| 85-105 | Make it yours |
| 105-115 | Break it on purpose |
| 115-120 | Show me + **Block 1 mini-quiz** (see `TEACHER_GUIDE.md`) |

## 🧠 Unplugged
1. **`for`:** "Repeat 4 times: clap, stomp." Everyone does it. Ask: *how many times?* We knew in advance.
2. **`while`:** "Keep walking until you touch the wall." How many steps? We don't know! The loop runs **until something changes**.
3. **Human Guess the Number:** one child picks a secret card from 1-20 without showing. The class guesses; the child says *too low / too high*. Count the guesses. Then ask: **"What did the child do every round?"** → compare, say low/high, count. That is exactly the program we're about to write.

## 🛠️ Guided build

### Step 1: `for` loops
```python
for i in range(3):
    print("Get ready...", 3 - i)
print("GO!")
```
`range(3)` gives `0, 1, 2`. Everything **indented** under `for` repeats. The unindented line runs once after.
**Try:** `range(10)`, then `range(1, 11)`. Make a rocket countdown from 10.

### Step 2: random
```python
import random
secret = random.randint(1, 20)
print("DEBUG: the secret is", secret)
```
`import random` loads the "dice toolbox". Run it three times: different each time. (The DEBUG line is a cheat for testing. We'll delete it at the end.)

### Step 3: `while` loops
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

> 🎮 `while` loops are the secret heartbeat of every game ever made. Next session you meet *the game loop*.

### Step 4: finish
Delete the DEBUG line. Compare with `code/s03_guess_the_number.py`.

## 🌟 Make it yours
- ⭐ Change the range to 1-100. Change the messages.
- ⭐⭐ Add `print("You have", 7 - tries, "tries left")`.
- ⭐⭐⭐ End the game after 7 tries even if the player hasn't found it. (Hint: change the `while` line: `while found == False and tries < 7:`.) Then add a message for running out of tries.

## 💥 Break it on purpose
| Break it | What happens | The lesson |
|---|---|---|
| Delete `tries = tries + 1` | Tries never counts | Boxes only change if you change them |
| Delete `found = True` | The game never ends! (**Stop** button in Thonny, or Ctrl+C) | An infinite loop: nothing makes it stop |
| Indent `print("Thanks")` under the loop | It prints every round | Indent decides what repeats |
| Type `abc` as a guess | `ValueError` | Same trap as Session 2. Players can break your program. |

## ✅ Show me
- [ ] Runs the game and finds the number.
- [ ] Can explain `for` vs `while` in one sentence each ("for = a known number of times; while = until something changes").
- [ ] Finished the mini-quiz (4/5 to pass; see the Teacher Guide).

## 🧑‍🏫 Teacher notes
- **Keep everyone on board:** `while` is the hardest idea of Block 1. Act it out again ("keep asking until...") before typing, and add a `print(tries)` inside the loop so they can *see* it repeat.
- **Stretch (for anyone ahead):** challenge: make the computer guess *your* number (binary search). Why is "always guess the middle" optimal?
- **Common stumbles:** off-by-one with `range`, infinite loops (teach the Stop button *now*), indentation after the `while` line.
- **Pacing:** if the full game isn't done by minute 100, let kids stop after Step 3 without the extra loop options. The hook already did the heavy lifting.
- **Session 4 prep:** run `s04_my_first_window.py` and check the window opens on every machine.

## 📇 Cheat card
```
for i in range(5):      repeat 5 times
    ...
while something:        repeat UNTIL something changes
    ...
import random
random.randint(1, 20)   a random whole number from 1 to 20
Stuck forever? Press the red STOP button.
```
