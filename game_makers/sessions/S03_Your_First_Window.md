# Session 3: Your First Window 🪟

**Time:** 2 h · **Answer file:** `code/s03_my_first_window.py`
**New ideas (3):** the game loop (Check → Update → Draw) · colours as numbers · the mouse

## 🎯 Mission
Open a real game window, and understand the **game loop**: the heartbeat of every game. You'll finish with a glowing ball that follows your mouse.

## 🧰 Before class
- Three coloured pencils/markers: red, green, blue. Graph/plain paper.
- Space in the room to move around.
- ✅ Check `pygame` opens a window on every machine (S00 test).

## ⏱️ Plan

| Min | Block |
|---|---|
| 0-10 | Warm-up: guess-the-number round. "Which loop was it? `for` or `while`?" |
| 10-25 | **Unplugged: be the game loop** + RGB paint recipes |
| 25-45 | Build 1: the window and the loop |
| 45-55 | Break |
| 55-85 | Build 2: colours, mouse, circle |
| 85-105 | Make it yours |
| 105-115 | Break it on purpose: move `screen.fill` |
| 115-120 | Show me |

## 🧠 Unplugged

**Be the game loop (10 min).** The teacher is the *Player*. Everyone else is the *Game*. Call out three phases, **in order, over and over, faster and faster**:

1. **CHECK:** look at the player. Did they raise a hand? (They are pressing a key.)
2. **UPDATE:** take **one** small step in the direction they pointed.
3. **DRAW:** freeze like a statue for a heartbeat.

Do it slowly, then at "60 times a second" speed (the whole room is a blur of tiny steps and freezes). **That is why a game feels like it's moving smoothly**: it's a flip-book running 60 pages a second.

**RGB recipes (5 min).** Every colour is three amounts: **R**ed, **G**reen, **B**lue, each 0-255. `(255, 0, 0)` = all red, nothing else. `(255, 255, 0)` = red + green = yellow! `(0, 0, 0)` = black. `(255,255,255)` = white. Kids pick a colour from the box of markers and invent a recipe for it.

## 🛠️ Guided build

New file `my_first_window.py`.

### Step 1: a window that opens
```python
import pygame

pygame.init()
WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My First Window")
clock = pygame.time.Clock()
```
▶ The window flashes and closes. That's right! Nothing keeps it open yet.

### Step 2: the loop keeps it alive
```python
running = True
while running:

    # 1. CHECK
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 3. DRAW
    screen.fill((10, 10, 40))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
```
▶ A dark blue window that stays open until you click the X.
- `pygame.event.get()` collects everything the player did.
- `fill` paints the whole window; `flip` **shows** what we painted.
- `clock.tick(60)` = "wait, so we run 60 times a second".

**Name it:** write `# 1. CHECK`, `# 2. UPDATE`, `# 3. DRAW` as comments in your file. The UPDATE slot is empty for now.

### Step 3: colours with names
Above the loop:
```python
SPACE_BLUE = (10, 10, 40)
ORANGE = (255, 160, 0)
```
Change `fill((10, 10, 40))` to `fill(SPACE_BLUE)`. Capital letters = a value that never changes.

### Step 4: follow the mouse
In the UPDATE slot:
```python
    mouse_pos = pygame.mouse.get_pos()
    radius = 20
    if pygame.mouse.get_pressed()[0]:
        radius = 40
```
In the DRAW slot, after `fill`:
```python
    pygame.draw.circle(screen, ORANGE, mouse_pos, radius)
```
▶ A ball follows you, and grows when you press the button. Compare with `code/s03_my_first_window.py`.

## 🌟 Make it yours
- ⭐ Change the background and ball colours. Make three of your own recipes.
- ⭐⭐ Make the ball bigger when you click, and give the window a title of your own.
- ⭐⭐⭐ Make the ball change colour when you click: set `colour = ORANGE` in UPDATE, and `colour = RED` inside the `if`. Use `colour` in `draw.circle`.

## 💥 Break it on purpose
**Move `screen.fill(SPACE_BLUE)` to *above* the loop** (before `while running`). Now the ball leaves a trail: you've made a paint program! Why? Because nothing erases the old picture. **A game has to repaint the whole scene every frame.** Put it back.

| Other breaks | What happens |
|---|---|
| Delete `pygame.display.flip()` | A black window. We painted but never showed it. |
| `clock.tick(5)` | Choppy slideshow: 5 frames a second |
| Delete the `for event` loop | The window can't be closed (use the Stop button!) |

## ✅ Show me
- [ ] A window with a ball that follows the mouse.
- [ ] Can point at the three loop phases in their code.
- [ ] Can answer: "Why does the loop run 60 times a second?"

## 🧑‍🏫 Teacher notes
- **Keep everyone on board:** type Steps 1-2 together line by line, then have them find the CHECK / UPDATE / DRAW phases in `s03_my_first_window.py` with highlighters on a printout.
- **Stretch (for anyone ahead):** ask for `pygame.time.get_ticks()` to print the real frame time, or draw a trail of 20 circles (a list!).
- **Common stumbles:** forgetting `pygame.init()`, the window opening behind other windows, `pygame.display.flip` without `()`, colours with more than 255.
- **Do not skip the unplugged game loop.** It's the single most important idea of the course.

## 📇 Cheat card
```
CHECK  -> for event in pygame.event.get():
UPDATE -> change the numbers
DRAW   -> screen.fill(...), pygame.draw..., pygame.display.flip()
       -> clock.tick(60)
Colour = (Red, Green, Blue), each 0-255
```
