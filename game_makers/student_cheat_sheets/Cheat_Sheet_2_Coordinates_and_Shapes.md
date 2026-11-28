# My Python Cheat Sheet 2: Session 4

<p class="sub">Name: ______________________ &nbsp;·&nbsp; Where is everything? Coordinates, boxes and shapes.</p>

<div class="card" markdown="1">

## 1. The screen is a grid

Every spot on the screen has two numbers: **(x, y)**.

<div class="fig">
<svg viewBox="0 0 300 215" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="DejaVu Sans Mono" font-size="11">
  <defs>
    <marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#c0392b"/></marker>
  </defs>
  <rect x="30" y="22" width="240" height="180" fill="#eef2ff" stroke="#222" stroke-width="2"/>
  <line x1="40" y1="34" x2="140" y2="34" stroke="#c0392b" stroke-width="2.5" marker-end="url(#ah)"/>
  <text x="146" y="38" fill="#c0392b" font-weight="bold">x grows</text>
  <line x1="40" y1="34" x2="40" y2="112" stroke="#c0392b" stroke-width="2.5" marker-end="url(#ah)"/>
  <text x="50" y="126" fill="#c0392b" font-weight="bold">y grows</text>
  <text x="50" y="139" fill="#c0392b" font-weight="bold">DOWN!</text>
  <circle cx="30" cy="22" r="4" fill="#222"/>
  <text x="4" y="14" font-weight="bold">(0, 0)</text>
  <text x="222" y="14">(800, 0)</text>
  <text x="4" y="214">(0, 600)</text>
  <text x="210" y="214">(800, 600)</text>
  <circle cx="150" cy="112" r="4" fill="#27ae60"/>
  <text x="158" y="116">(400, 300)</text>
  <text x="158" y="129" fill="#555">the middle</text>
  <circle cx="240" cy="172" r="4" fill="#2c3e9e"/>
  <text x="150" y="176">(700, 500)</text>
</svg>
</div>

- **`(0, 0)` is the TOP-LEFT corner.**
- **x** goes **right** →. **y** goes **DOWN** ↓.
- In maths class y goes up. **In games, y goes down.** Everyone mixes this up at first!
- First number = **x** (across). Second number = **y** (down). Never swap them.

</div>

<div class="card" markdown="1">

## 2. Which way do I go?

| I want to go... | Change | Example |
|---|---|---|
| right → | **add** to x | `x + 50` |
| left ← | **take away** from x | `x - 50` |
| down ↓ | **add** to y | `y + 50` |
| up ↑ | **take away** from y | `y - 50` |

<p class="formula">Going <b>UP</b> means a <b>SMALLER</b> y.</p>

</div>

<div class="card" markdown="1">

## 3. A `Rect` is an invisible box

```python
player = pygame.Rect(370, 520, 60, 40)
#                    x    y    width height
```

<div class="fig">
<svg viewBox="0 0 300 130" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="DejaVu Sans Mono" font-size="11">
  <defs>
    <marker id="a2" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#222"/></marker>
  </defs>
  <rect x="90" y="30" width="150" height="80" fill="#c8f7da" stroke="#222" stroke-width="2"/>
  <circle cx="90" cy="30" r="4.5" fill="#c0392b"/>
  <text x="4" y="22" fill="#c0392b" font-weight="bold">(x, y) = top-left</text>
  <line x1="92" y1="122" x2="238" y2="122" stroke="#222" stroke-width="1.5" marker-start="url(#a2)" marker-end="url(#a2)"/>
  <text x="140" y="74" font-weight="bold">player</text>
  <text x="128" y="118" font-size="10">width = 60</text>
  <line x1="252" y1="32" x2="252" y2="108" stroke="#222" stroke-width="1.5" marker-start="url(#a2)" marker-end="url(#a2)"/>
  <text x="258" y="66" font-size="10">height</text>
  <text x="258" y="79" font-size="10">= 40</text>
</svg>
</div>

- `Rect(x, y, width, height)`: the **top-left corner** is at `(x, y)`.
- A Rect is **invisible**. It only remembers where the box is. To see it, you must **draw** it (box 5).
- Make Rects **above** the game loop: once, not 60 times a second.

**In the middle:** `//` divides and throws away the leftover (`7 // 2` is `3`).

```python
# 800 // 2 - 30 = 370
player = pygame.Rect(WIDTH // 2 - 30,
                     HEIGHT - 80, 60, 40)
```

Half the width (30) left of the middle. `HEIGHT - 80` = 80 up from the bottom.

</div>

<div class="card" markdown="1">

## 4. A Rect knows its own edges

<div class="fig">
<svg viewBox="0 0 300 140" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="DejaVu Sans Mono" font-size="11">
  <rect x="95" y="35" width="120" height="70" fill="#c8f7da" stroke="#222" stroke-width="2"/>
  <line x1="155" y1="35" x2="155" y2="105" stroke="#888" stroke-dasharray="4 3"/>
  <line x1="95" y1="70" x2="215" y2="70" stroke="#888" stroke-dasharray="4 3"/>
  <circle cx="155" cy="70" r="3.5" fill="#222"/>
  <text x="128" y="26" font-weight="bold">.top</text>
  <text x="88" y="122" font-weight="bold">.bottom</text>
  <text x="44" y="74" font-weight="bold">.left</text>
  <text x="221" y="74" font-weight="bold">.right</text>
  <text x="160" y="136" fill="#555">.centerx</text>
  <line x1="155" y1="105" x2="155" y2="128" stroke="#888" stroke-dasharray="4 3"/>
  <text x="160" y="64" fill="#555" font-size="10">.center</text>
</svg>
</div>

For `player = pygame.Rect(370, 520, 60, 40)`:

| Ask the Rect | Answer | How? |
|---|---|---|
| `player.left` &nbsp; `player.x` | `370` | x |
| `player.right` | `430` | 370 + 60 |
| `player.top` &nbsp; `player.y` | `520` | y |
| `player.bottom` | `560` | 520 + 40 |
| `player.centerx` | `400` | the middle, across |
| `player.centery` | `540` | the middle, down |

Try it: `print(player.right)`

</div>

<div class="card" markdown="1">

## 5. Draw shapes

```python
GREEN = (0, 255, 100)

# a box: give it a Rect
pygame.draw.rect(screen, GREEN, player)

# a circle: centre, then radius
pygame.draw.circle(screen, GREEN,
                   (400, 300), 20)

```

Every draw tool wants: **where** (`screen`), **what colour**, then **where on the screen**. A **polygon** wants a **list** of corner points: see box 6.

**Where does each line go?** Colours and boxes go **above** the loop. Drawing goes **inside** it.

```python
import pygame
# ... window + clock (Session 3)
GREEN = (0, 255, 100)      # colours
player = pygame.Rect(...)  # boxes

running = True
while running:
    # 1. CHECK: the X button
    # 2. DRAW, in this order:
    screen.fill(SPACE_BLUE)  # a. paint all
    pygame.draw.rect(...)    # b. shapes
    pygame.display.flip()    # c. show it
    clock.tick(60)
```

**The last shape drawn is on top.** Draw before `fill` and it gets painted over!

</div>

<div class="card" markdown="1">

## 6. The ship's nose

```python
pygame.draw.polygon(screen, GREEN, [
    (player.left, player.top),
    (player.right, player.top),
    (player.centerx, player.top - 25),
])
```

<div class="fig">
<svg viewBox="0 0 300 140" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="DejaVu Sans Mono" font-size="10">
  <polygon points="100,70 200,70 150,25" fill="#7ee2a8" stroke="#222" stroke-width="2"/>
  <rect x="100" y="70" width="100" height="55" fill="#c8f7da" stroke="#222" stroke-width="2"/>
  <circle cx="100" cy="70" r="3.5" fill="#c0392b"/>
  <circle cx="200" cy="70" r="3.5" fill="#c0392b"/>
  <circle cx="150" cy="25" r="3.5" fill="#c0392b"/>
  <text x="2" y="66">(left, top)</text>
  <text x="206" y="66">(right, top)</text>
  <text x="160" y="16">(centerx, top - 25)</text>
  <text x="128" y="102" font-size="11" font-weight="bold">player</text>
</svg>
</div>

The tip is **above** the box, so we **take away** 25 from y.

Because the points use `player.left`, `player.top`... the nose **follows the box** wherever it goes.

</div>

<div class="card" markdown="1">

## 7. Stars with a loop

```python
WHITE = (255, 255, 255)
for i in range(8):
    x = 60 + i * 100
    pygame.draw.circle(screen, WHITE,
                       (x, 50), 2)
```

| `i` | 0 | 1 | 2 | 3 | ... | 7 |
|---|---|---|---|---|---|---|
| `x` | 60 | 160 | 260 | 360 | ... | 760 |

All the stars have **y = 50**, so they make a row near the **top**.

</div>

<div class="card" markdown="1">

## 8. Make it yours

Build your ship from the edges of `player`, so it **stays in one piece** when you move the box.

```python
ORANGE = (255, 160, 0)
# a flame UNDER the ship: y gets bigger
pygame.draw.polygon(screen, ORANGE, [
    (player.centerx - 10, player.bottom),
    (player.centerx + 10, player.bottom),
    (player.centerx, player.bottom + 20),
])
# a wing on the LEFT: x gets smaller
pygame.draw.polygon(screen, GREEN, [
    (player.left, player.top + 10),
    (player.left, player.bottom),
    (player.left - 20, player.bottom),
])
```

Ideas: a second wing on the right, a cockpit (`draw.circle` at `player.center`), a moon, a planet in a corner, a second enemy.

**Test it:** change the numbers in `player = pygame.Rect(...)`. Does the whole ship move together?

</div>

<div class="card" markdown="1">

## 9. Bugs of the day

| What you see | Why | Fix |
|---|---|---|
| The nose points **down** into the ship | `top + 25` goes **down** | use `top - 25` |
| My shape is in the wrong place | x and y swapped | `(x, y)`: across first, then down |
| `function takes at most 4 arguments` | the polygon points are not in a list | put `[` `]` around the points |
| `missing required argument 'radius'` | the circle has no size | add a number at the end |
| `NameError: name 'GREEN' is not defined` | colour used before it was made | add `GREEN = (...)` at the top |
| I see nothing | drawn **before** `fill`, or no `flip()` | `fill` first, `flip()` last |

</div>
