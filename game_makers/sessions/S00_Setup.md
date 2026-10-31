# Session 0: Setup 🔧

**Time:** 30 minutes (before Session 1, or the first half hour of it) · **Files:** none yet

## 🎯 Mission
Get a computer ready to make games, and make sure a window opens.

## 🧑‍🏫 Before class (do this yourself if you can)
Installing software is the most boring way to lose 40 minutes with a room of 8-year-olds. If you control the machines, **pre-install** everything and use this session to practise only the last two steps.

- Python 3.10 or newer from python.org (tick "Add Python to PATH" on Windows).
- **Thonny** (thonny.org), the beginner editor. In Thonny: *View → Increase font size* until the text is big (16+ pt, so the projector and younger eyes can read it).
- PyGame: Thonny menu *Tools → Manage packages → search `pygame` → Install*. Or in a terminal: `pip install pygame`.
- Copy the `code/` folder onto each machine's desktop. Kids open files from there.

> If the PNG test below fails with "File is not a Windows BMP file" or "extended image format not available", the PyGame build has no image support. Install `pygame-ce` instead (`pip install pygame-ce`); everything in this course works the same.

## ⏱️ Plan

| Min | What |
|---|---|
| 0-5 | "What is a program?" Ask the room what they think is inside a game. Collect answers on the board. |
| 5-15 | Open Thonny. Tour it: the editor (where we write), the Shell (where answers appear), the green ▶ button. |
| 15-25 | Run the test program below. Fix anyone who sees red text. |
| 25-30 | Run `s13_coin_quest.py` on the projector: "In 26 hours, you will have built this." |

## 🛠️ Test program

Make a new file, type this, and save it as `test.py` *in the `code` folder*:

```python
import pygame
pygame.init()
screen = pygame.display.set_mode((400, 300))
hero = pygame.image.load("assets/hero_0.png")
print("PyGame works! Version", pygame.version.ver)
pygame.quit()
```

Press ▶. You should see `PyGame works!` in the Shell. No window is expected; it opens and closes in a blink.

**Red text?** Read `TROUBLESHOOTING.md`, section "Setup".

## ✅ Show me
- [ ] The test prints "PyGame works!".
- [ ] You can open `s13_coin_quest.py`, press ▶, and play.
- [ ] You can find the Shell and the editor and say which is which.

## 🧑‍🏫 Teacher notes
- **Keep everyone on board:** sit next to anyone who looks lost; typing paths and menus is new for many of the younger students. Make the font big. Don't explain what `import` means yet: "it brings in the game toolbox".
- **Do not** skip the finale: seeing the finished game is the reason they come back for session 1.
- Tell everyone about the **Golden Habit** you will repeat all course: *when something goes red, read the last line out loud.*
