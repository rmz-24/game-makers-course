# Session 1: Talk to the Computer 💬

**Time:** 2 h · **Answer file:** `code/s01_info_card.py`
**New ideas (only 3):** `print()` · strings · variables

## 🎯 Mission
Make the computer say things, and teach it to remember things. By the end you have your own **Info Card**, and you know what to do when the computer shouts back in red.

## 🧰 Before class
- Paper, pens, sticky notes. Three paper cups. A handful of coins/tokens.
- Everyone's `code/` folder open in Thonny, font size big.

## ⏱️ Plan

| Min | Block |
|---|---|
| 0-10 | Welcome. Show the finished Coin Quest. "You will build this." Hand out `TROUBLESHOOTING.md` page 1. |
| 10-25 | **Unplugged: Robot Instructions** (below) |
| 25-45 | Build 1: `print()` |
| 45-55 | Break |
| 55-85 | Build 2: variables |
| 85-105 | Make it yours: the Info Card |
| 105-115 | Break it on purpose: **read the red text** |
| 115-120 | Show me |

## 🧠 Unplugged: Robot Instructions (15 min)
Pairs. One child is the **Robot**, the other is the **Programmer**.
1. The Programmer writes instructions on paper to make the Robot walk to the door and sit on a chair. Only these commands are allowed: `step forward`, `turn left`, `turn right`, `sit`.
2. The Robot follows the paper **exactly**, even when it's silly (walking into a wall).
3. Swap. Debrief: *"Why did the Robot bump into the table? Was the Robot stupid?"* No: **computers do exactly what you write, never what you meant.** That is the whole job of a programmer.

**Variables as cups:** put 3 coins in a cup labelled `coins`. "What's in `coins`?" 3. Add 5: "now `coins` is 8". The *label* stays, the *contents* change.

## 🛠️ Guided build

Open a new file in Thonny. Save it as `my_info_card.py`.

### Step 1: print
```python
print("Hello, world!")
print("I am learning to make games!")
```
▶ You should see both lines in the Shell.
**Try:** change the words inside the quotes. Add a third line. Why do we need quote marks? (Text is a "string": it's *words*, not a command.)

### Step 2: a variable is a labelled box
```python
name = "Sara"
age = 12
print("Name:", name)
print("Age:", age)
```
`=` doesn't mean "equal" here. It means **put this into the box**. The label goes on the left.
▶ Change `"Sara"` to your own name.

> ✋ Pause. Ask the room: *"What will `print(name)` show if we change the first line?"* Let them predict **before** running.

### Step 3: boxes can change
```python
coins = 3
print("Coins:", coins)
coins = coins + 5
print("I found 5 more! Now:", coins)
```
Read `coins = coins + 5` as *"take what's in the box, add 5, put the answer back in the box"*. Use the cup demo again.

### Step 4: the card
Compare your file with `code/s01_info_card.py`. Add a `favourite_game` and an `age` that grows by one.

## 🌟 Make it yours
- ⭐ Put your own details on the card (name, age, favourite game).
- ⭐⭐ Add 3 more boxes: `pet`, `favourite_colour`, `lucky_number`. Print them all. Make a border out of `"-------"`.
- ⭐⭐⭐ Add `birth_year = 2013` and print `2026 - birth_year` as the age. What happens if you forget the quotes around a word? (Hint: read the red text!)

## 💥 Break it on purpose: "Read the red text" (10 min)
Everyone makes **one** mistake on purpose, then fixes it. The teacher walks around.

| Break it | What you'll see | The lesson |
|---|---|---|
| Delete a closing `"` | `SyntaxError: unterminated string literal` | Quotes come in pairs |
| Write `Print("hi")` | `NameError: name 'Print' is not defined` | Capital letters matter |
| `print(nme)` | `NameError: name 'nme' is not defined` | A typo in a label = a box that doesn't exist |
| Add a space at the start of a line | `IndentationError` | Python cares about spaces at the start of a line |

**The Golden Habit:** look at the **last line** of the red text. It names the problem and the **line number**. Read it out loud, then go and look at that line.

## ✅ Show me
- [ ] Runs `my_info_card.py` and the card shows their own details.
- [ ] Can say what a variable is ("a labelled box").
- [ ] Made an error on purpose and read the last line out loud.

## 🧑‍🏫 Teacher notes
- **Keep everyone on board:** if time is short, skip Step 3's `coins + 5`. The cup demo is the key moment; let them type every line themselves, slowly.
- **Stretch (for anyone ahead):** add `type(age)` and `type(name)`, then ask why they differ. Preview f-strings: `print(f"I am {age}")`.
- **Common stumbles:** typing curly quotes from a word processor, forgetting to save before ▶, `print` with a capital P.
- **Emoji in `print`** can show up as boxes on some systems. This course uses plain text on purpose.
- **Pacing rule:** if 3+ kids are stuck at Step 2 at minute 70, stay there. The cups matter more than finishing the card.

## 📇 Cheat card
```
print("words")        show something
name = "Sara"         put "Sara" in the box called name
coins = coins + 5     add 5 to what's in the box
Red text? -> read the LAST line, then find the line number.
```
