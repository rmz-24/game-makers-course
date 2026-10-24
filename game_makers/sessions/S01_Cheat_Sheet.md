# Session 1 Cheat Sheet: Talk to the Computer 💬

**2 h · answer file `code/s01_info_card.py` · 3 ideas only:** `print()` · strings · variables

**Goal:** every student leaves with their own `my_info_card.py` and can read the last line of red text.

**Bring:** paper, pens, sticky notes, 3 paper cups, coins/tokens, `TROUBLESHOOTING.md` page 1. Thonny open, big font.

## Timeline

| Min | Block | Key line to say |
|---|---|---|
| 0-10 | Welcome. Show finished Coin Quest. Hand out troubleshooting page. | "You will build this." |
| 10-25 | **Robot Instructions** (pairs: Robot + Programmer; `step forward`, `turn left`, `turn right`, `sit`) | "Computers do exactly what you write, never what you meant." |
| 25-45 | **Build 1: print** | "Quotes mean *words*, not a command." |
| 45-55 | Break (no screens) | |
| 55-85 | **Build 2: variables** (cups demo) | "`=` means *put this in the box*." |
| 85-105 | **Make it yours**: the Info Card | ⭐ details · ⭐⭐ 3 more boxes + border · ⭐⭐⭐ `2026 - birth_year` |
| 105-115 | **Break it on purpose** | "Read the LAST line, then find the line number." |
| 115-120 | Show me | check the 3 boxes below |

## Code to type (small steps, run after each)

```python
print("Hello, world!")                 # Step 1
name = "Sara"                          # Step 2
age = 12
print("Name:", name)
coins = 3                              # Step 3
coins = coins + 5                      # "take it out, add 5, put it back"
print("Now:", coins)
```

**Cups demo:** 3 coins in the cup labelled `coins`. Add 5 → 8. The label stays, the contents change.
**Pause and predict:** "What will `print(name)` show if I change line 1?" Predict *before* running.

## Break it on purpose

| Break it | You'll see | Lesson |
|---|---|---|
| Delete a closing `"` | `SyntaxError: unterminated string literal` | Quotes come in pairs |
| `Print("hi")` | `NameError: name 'Print' is not defined` | Capitals matter |
| `print(nme)` | `NameError: name 'nme' is not defined` | A typo = a box that doesn't exist |
| Space at line start | `IndentationError` | Leading spaces matter |

## Watch out for

- Curly quotes pasted from a word processor. Forgetting to save before ▶. Capital `P` in `print`.
- **Pacing:** 3+ kids stuck at Step 2 at minute 70? Stay there. The cups matter more than the card. Short on time? Skip `coins + 5`.
- **Stretch:** `type(age)` vs `type(name)`, then preview `print(f"I am {age}")`.
- No emoji in `print` (boxes on some systems).

## ✅ Show me

- [ ] Runs `my_info_card.py` with their own details
- [ ] Can say what a variable is ("a labelled box")
- [ ] Made an error on purpose and read the last line out loud
