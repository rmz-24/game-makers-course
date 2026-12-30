# 🆘 Troubleshooting: when the computer shouts in red

> **The Golden Habit:** when something goes red, **read the last line out loud.** It tells you *what* went wrong and *where*.

Print this page. Pin it next to the screen.

## 1. How to read a red error

```
Traceback (most recent call last):
  File "my_game.py", line 22, in <module>
    score = score + "1"
TypeError: unsupported operand type(s) for +: 'int' and 'str'
```

| Part | Meaning |
|---|---|
| **Last line** (`TypeError: ...`) | **What** went wrong. Start here. |
| `line 22` | **Where**. Go to that line (Thonny shows line numbers). |
| The line of code under it | The line that failed (the *cause* is often a line or two above). |

**Three questions:** 1) What does the last line say? 2) Which line number? 3) What did I change just before it broke?

## 2. The 15 most common mistakes

| # | You see | The mistake | The fix |
|---|---|---|---|
| 1 | `SyntaxError: expected ':'` | No colon after `if`, `while`, `for`, `def` | Add `:` at the end of the line |
| 2 | `IndentationError: expected an indented block` | A line under `if/for/while/def` isn't pushed in | Press Tab (4 spaces) under it |
| 3 | `IndentationError: unindent does not match` | Mixed tabs and spaces | Select the lines and re-indent them the same way |
| 4 | `NameError: name 'plyer' is not defined` | A typo in a variable name, or you used it before making it | Match spelling exactly (capital letters count!) |
| 5 | `SyntaxError: unterminated string literal` | Opening `"` with no closing `"` | Close the quote |
| 6 | `TypeError: can only concatenate str (not "int")` | Glued words and a number with `+` | Use `str(score)`: `"Score: " + str(score)` |
| 7 | `ValueError: invalid literal for int()` | `int()` of something that isn't a number (e.g. the player typed `abc`) | Check the input, or just type a number |
| 8 | `TypeError: '>' not supported between 'str' and 'int'` | Forgot `int()` on `input()` | `x = int(input(...))` |
| 9 | `SyntaxError: invalid syntax` on an `if` line | Used `=` instead of `==` | `==` asks, `=` puts |
| 10 | `FileNotFoundError: ... assets/hero_0.png` | You're running from the wrong folder, or the file name is wrong | Save and run the file **inside the `code` folder**, next to `assets` |
| 11 | `pygame.error: video system not initialized` | Forgot `pygame.init()` or used something after `pygame.quit()` | `pygame.init()` at the top; `pygame.quit()` only at the very end |
| 12 | The window opens and closes at once | No game loop | Check `while running:` and that `running` starts as `True` |
| 13 | A black / blank window | Forgot `pygame.display.flip()` | Add it at the end of the loop |
| 14 | `IndexError: list index out of range` | Asked for item 7 in a list of 4 | Use `frames[number % len(frames)]` |
| 15 | `ValueError: list.remove(x): x not in list` | Removed the same thing twice | Add `break` after the first removal; loop over a copy `things[:]` |

## 3. Game-specific problems

| Problem | Likely cause |
|---|---|
| The ship doesn't move | Is the window selected? Click on it first. Did you use `get_pressed()` in the loop (not before it)? |
| It moves the wrong way | Swap `+` and `-`. Remember: y grows **downwards**. |
| One laser per frame / a beam | You used `get_pressed()` for SPACE. Use `KEYDOWN` (a single tap). |
| Lasers don't hit | Is your laser being drawn where the Rect actually is? Print `laser` and `enemy` to compare. |
| The game gets slower and slower | Things are never removed from a list. Add cleanup for off-screen items. |
| Pictures have black boxes | You forgot `.convert_alpha()`. |
| The hero falls through the floor | The ground check runs before gravity. Gravity must come first. |
| The hero sticks to walls | Collision for both axes at once. Do **sideways first, then up/down**. |
| The hero can't jump | `on_ground` is `False`. Did you set it to `True` when landing? Is the jump inside `KEYDOWN`? |
| The camera shows empty sky | Check the `camera_x` limits (not below 0, not above `LEVEL_WIDTH - WIDTH`). |
| The hero walks off the screen but the world stays | You forgot to subtract `camera_x` when drawing the hero. |
| An unbeatable level | Platforms too high/far. **At most 3 tiles up and 3 tiles across, but only 2 across when it is 3 up.** |

## 4. Setup problems

| Problem | Fix |
|---|---|
| `ModuleNotFoundError: No module named 'pygame'` | Install it: Thonny → *Tools → Manage packages → pygame-ce*. Or `pip install pygame-ce`. |
| `pygame.error: File is not a Windows BMP file` / "extended image format not available" | This PyGame build can't read PNGs (some builds for brand-new Python versions). Install the drop-in replacement: `pip uninstall pygame`, then `pip install pygame-ce`. |
| `NotImplementedError: font module not available` / "circular import" on `pygame.font` | Plain `pygame` 2.6.1 on Python 3.14 was built without fonts. Same fix: `pip uninstall pygame`, then `pip install pygame-ce`. |
| No sound, or `pygame.error: ALSA ...` / `mixer not initialized` | The computer has no audio device. The game still works: sound is optional. |
| The window is tiny or huge | Screen scaling: lower `WIDTH`/`HEIGHT`, or change the display scale in system settings. |
| Can't find the Shell | In Thonny: *View → Shell*. |
| The program won't stop | Press the red **Stop** button in Thonny, or Ctrl+C in a terminal. |

## 5. Debugging tricks (use them *before* asking for help)

1. **`print()` is your flashlight.** Not sure what a variable holds? `print(hero_vy)`.
2. **Comment it out.** Put `#` in front of the suspicious lines and see if the problem disappears.
3. **Change one thing at a time.** Then run.
4. **Undo.** Ctrl+Z until it worked, then try again.
5. **Explain it to a rubber duck.** Say what each line does out loud. You'll often hear the bug.
6. **Compare with the answer file.** `code/sXX_*.py` is the answer key. Find *the first difference*.
7. **Ask a friend before the teacher.** Then show them the last line of the error.

> 🏅 Every programmer in the world has made all 15 of these mistakes. Fixing them is the skill. You're not stuck, you're **debugging**.
