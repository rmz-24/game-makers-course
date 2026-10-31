# Session 6: Pew Pew! 🔫

**Time:** 2 h · **Answer file:** `code/s06_pew_pew.py` · **Catch-up starter:** `code/s06_pew_pew_starter.py`
**New ideas (3):** lists (`append`, `remove`) · a single key tap (`KEYDOWN`) · loop over a copy (`lasers[:]`)

## 🎯 Mission
Press SPACE to fire a laser. Fire many. Make them fly up and disappear when they leave the screen.

## 🧰 Before class
- 12 index cards ("lasers"). A table with a line of tape across the top edge ("the top of the screen").
- Optional: a deck of cards for "shuffle and deal".

## ⏱️ Plan

| Min | Block |
|---|---|
| 0-10 | Warm-up: fly the ship. "What's the difference between `.x` and `.centerx`?" |
| 10-25 | **Unplugged: laser cards on the table** |
| 25-45 | Build 1: the list and the key tap |
| 45-55 | Break |
| 55-85 | Build 2: moving and cleaning up lasers |
| 85-105 | Make it yours |
| 105-115 | Break it on purpose |
| 115-120 | Show me |

## 🧠 Unplugged: laser cards (15 min)
The table is the screen; the top edge is where lasers disappear.
- **The list** = the pile of cards in a row on the table. Start with an empty table: `lasers = []`.
- **`append`** = a child puts a new card at the bottom of the table (SPACE pressed).
- **Every frame** (teacher claps): each card moves **one step up**. (A `for` loop that visits every card.)
- **`remove`** = when a card crosses the top line, pick it up and put it away.
- **The trap:** "Everyone pick up a card *while I am still pointing at each one in order*." The teacher loses their place and skips cards! Fix: the teacher walks along a **photocopy of the row** (a copy) while others pick up from the real one. That is `lasers[:]`: *loop over a copy, change the real list.*

**KEYDOWN vs held:** hold a finger down on the table. "Is the key held?" yes. "Did I just tap it?" Only the *moment of tapping* counts. We shoot on the tap.

## 🛠️ Guided build

Save As `pew_pew.py` from your Session 5 file.

### Step 1: an empty list
Above the loop:
```python
lasers = []
laser_speed = 9
```
Add `YELLOW = (255, 255, 0)`.

### Step 2: shoot on the tap (CHECK phase)
Inside the `for event` loop:
```python
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                new_laser = pygame.Rect(player.centerx - 3, player.top - 25, 6, 18)
                lasers.append(new_laser)
```
`append` adds a new Rect to the **end** of the list. The laser starts at the nose.

### Step 3: draw them all
In DRAW:
```python
    for laser in lasers:
        pygame.draw.rect(screen, YELLOW, laser)
```
▶ Press SPACE. A laser appears. It doesn't move yet, so pressing again stacks more.

### Step 4: move them, and clean up (UPDATE)
```python
    for laser in lasers[:]:
        laser.y = laser.y - laser_speed
        if laser.bottom < 0:
            lasers.remove(laser)
```
`lasers[:]` is a **copy** of the list. We walk the copy, but `remove` from the real one, so we never lose our place. ▶ Pew pew! Compare with `code/s06_pew_pew.py`.

> 🧹 Why remove them? If we didn't, the list would grow forever and the game would crawl. **Always tidy up what you don't need.**

## 🌟 Make it yours
- ⭐ Change `laser_speed` and the laser colour. Make fat or skinny lasers.
- ⭐⭐ Print `len(lasers)` every frame. How many lasers exist at once? Does it ever go down?
- ⭐⭐⭐ Add a **cooldown**: a `shoot_timer` that counts up, and only shoot if it's more than 15. Or fire two lasers at once from the ship's wing tips.

## 💥 Break it on purpose
| Break it | What happens | The lesson |
|---|---|---|
| Delete the `if laser.bottom < 0` cleanup and `print(len(lasers))` | The number only goes up | Lasers pile up offscreen forever |
| Loop `for laser in lasers:` (without `[:]`) while removing | Some lasers freeze for a frame or skip | Never change a list you're looping over directly |
| Use `get_pressed()[K_SPACE]` instead of KEYDOWN | A laser every frame: a solid yellow beam! | Held vs tapped |

## ✅ Show me
- [ ] Press SPACE: lasers fly up and vanish at the top.
- [ ] Can explain `append` and `remove` with the card demo words.
- [ ] Can say why we use `[:]` ("loop over a copy").

## 🧑‍🏫 Teacher notes
- **If someone falls behind:** catch-up starter `s06_pew_pew_starter.py` (blanks: `append`, `-`). Treat `[:]` as a pattern ("loop over a copy, always write it"); the full why can wait.
- **Stretch (for anyone ahead):** ask them to implement a laser using a **dict** or a class, or the list-comprehension version of the cleanup, and compare.
- **Common stumbles:** `lasers.append(laser)` inside the `for` loop (infinite lasers), forgetting to indent under KEYDOWN, drawing but not moving.
- One pattern, used everywhere from now on: `for thing in things[:]:` … `things.remove(thing)`.

## 📇 Cheat card
```
lasers = []                  an empty list
lasers.append(new_laser)     add one
lasers.remove(laser)         take one away
for laser in lasers[:]:      loop over a COPY, so remove is safe
event.type == pygame.KEYDOWN   a single tap
```
