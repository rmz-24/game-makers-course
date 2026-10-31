# Session 5: Where Is Everything? 📍

**Time:** 2 h · **Answer file:** `code/s05_ship_on_screen.py`
**New ideas (3):** coordinates (x right, **y DOWN**) · `Rect` · drawing shapes

## 🎯 Mission
Learn how the computer finds a spot on the screen, then draw your spaceship, an enemy and a laser exactly where you want them.

## 🧰 Before class
- Graph paper (1 cm squares), pencils. Masking tape.
- Tape a 6 × 6 grid on the floor (squares ~50 cm) and number columns 0-5 left→right and rows 0-5 **top→bottom**.

## ⏱️ Plan

| Min | Block |
|---|---|
| 0-10 | Warm-up: run last session's file. "Which phase draws the ball?" |
| 10-25 | **Unplugged: Treasure map & the floor grid** |
| 25-45 | Build 1: a `Rect` and the ship |
| 45-55 | Break |
| 55-85 | Build 2: enemy, laser, stars with a loop |
| 85-105 | Make it yours: design your ship |
| 105-115 | Break it on purpose: flip the y |
| 115-120 | Show me |

## 🧠 Unplugged

**The Floor Grid (10 min).** A child stands on the start square at the **top-left**, which is `(0, 0)`.
"Go to x = 3, y = 2." (3 squares right, 2 squares *down*.) Repeat with others. Ask: *"Where is (0, 5)?"* Bottom-left. *"Where does y get bigger?"* **Going DOWN.** In maths class it goes up; in games it goes down. Everyone gets this wrong at first. That's normal.

**Treasure map (5 min).** On graph paper, hide a treasure at (7, 3). Swap papers and find each other's treasures by coordinates.

## 🛠️ Guided build

New file `ship_on_screen.py`. Start from your Session 4 file (Save As) and **delete the mouse code**.

### Step 1: a Rect is an invisible box
Above the loop:
```python
player = pygame.Rect(WIDTH // 2 - 30, HEIGHT - 80, 60, 40)
```
`Rect(x, y, width, height)`: its top-left corner is at `(x, y)`; it's `60` wide and `40` tall. (`//` is divide-and-round-down; it finds the middle.)

In DRAW, after `fill`:
```python
    pygame.draw.rect(screen, GREEN, player)
```
(add `GREEN = (0, 255, 100)` with your other colours.) ▶ A green box at the bottom-centre.

### Step 2: a Rect knows its own edges
Every Rect has `.left`, `.right`, `.top`, `.bottom`, `.centerx`, `.centery`, and `.x`, `.y`. Print `player.right`. Does it equal `x + width`?

### Step 3: shapes. The nose
```python
    pygame.draw.polygon(screen, GREEN, [
        (player.left, player.top),
        (player.right, player.top),
        (player.centerx, player.top - 25),
    ])
```
A polygon is a list of corner points. The nose tip is *above* the box, so we **subtract** from y.

### Step 4: enemy, laser, stars
```python
enemy = pygame.Rect(200, 120, 40, 40)
laser = pygame.Rect(player.centerx - 3, 350, 6, 18)
```
Draw them in RED and YELLOW. Then a row of stars with a loop (callback to Session 2!):
```python
    for i in range(8):
        pygame.draw.circle(screen, WHITE, (60 + i * 100, 50), 2)
```
Compare with `code/s05_ship_on_screen.py`.

## 🌟 Make it yours
- ⭐ Change the ship's colour and size. Move the enemy and laser.
- ⭐⭐ Add a second enemy, a moon (`draw.circle`), and a planet in a corner.
- ⭐⭐⭐ Design your own ship with 3+ shapes (wings, cockpit, flame) using `player.left`, `.right`, `.bottom` so it still hangs together if you move the Rect.

## 💥 Break it on purpose
- Change `player.top - 25` to `player.top + 25`. The nose points *down* into the ship! Why? (y goes down.)
- Make `player` start at `(0, 0)`. Where does it appear? (Top-left!)
- Make a Rect with a negative width. What happens?

## ✅ Show me
- [ ] A window with a ship (box + nose), an enemy, a laser and stars.
- [ ] Can say: "Where is (0,0)? Which way does y grow?"
- [ ] Can name two Rect properties (`.top`, `.centerx`...).

## 🧑‍🏫 Teacher notes
- **Keep everyone on board:** the floor grid is the point. If typing falls behind, give them `s05_ship_on_screen.py` and have them change numbers and predict where each shape moves.
- **Stretch (for anyone ahead):** have them draw the ship with `pygame.Surface` and `SRCALPHA` as a preview of sprites.
- **Common stumbles:** `(x, y)` vs `(y, x)`, forgetting the list brackets in `polygon`, trailing commas.
- **The "y goes down" confusion is the #1 bug of this lesson.** Come back to the floor grid whenever someone's ship is upside down.

## 📇 Cheat card
```
(0, 0) is the TOP-LEFT.  x -> right.   y -> DOWN.
box = pygame.Rect(x, y, width, height)
box.left  box.right  box.top  box.bottom  box.centerx
pygame.draw.rect(screen, COLOUR, box)
pygame.draw.circle(screen, COLOUR, (x, y), radius)
pygame.draw.polygon(screen, COLOUR, [(x,y), (x,y), (x,y)])
```
