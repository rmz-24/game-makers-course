# My Python Cheat Sheet 4: Session 7

<p class="sub">Name: ______________________ &nbsp;·&nbsp; Enemies fall from the sky. Your lasers knock them out. Every hit scores a point.</p>

<div class="card" markdown="1">

## 1. Enemies = lasers, the other way up

You already know this pattern from the lasers. Enemies use **the same 4 steps**:

| Step | Lasers (Session 6) | Enemies (today) |
|---|---|---|
| **Make** a list | `lasers = []` | `enemies = []` |
| **Add** one | when you tap SPACE | every 40 frames |
| **Move** them | `y - laser_speed` (up) | `y + enemy_speed` (down) |
| **Clean up** | `bottom < 0` (off the top) | `top > HEIGHT` (off the bottom) |
| **Draw** them | `YELLOW` | `RED` |

<p class="formula">Same pattern, new things. Once you know it, you can make <b>anything</b> rain down!</p>

</div>

<div class="card" markdown="1">

## 2. Random numbers: `random.randint`

```python
import random    # at the VERY top

random.randint(1, 6)     # like rolling a die
```

`randint(a, b)` picks a **whole number** from `a` to `b`. Both ends **can** come out.

| Code | Could give... |
|---|---|
| `random.randint(1, 6)` | `1` `2` `3` `4` `5` or `6` |
| `random.randint(0, 1)` | `0` or `1` (a coin flip!) |
| `random.randint(30, 70)` | any size from 30 to 70 |
| `random.randint(0, WIDTH - enemy_size)` | any x where the enemy **fits** (box 4) |

Run it twice: you get different numbers. That's what makes a game **surprising**.

</div>

<div class="card" markdown="1">

## 3. The spawn timer counts frames

```python
spawn_timer = 0      # above the loop

# UPDATE, inside the loop
spawn_timer = spawn_timer + 1
if spawn_timer > 40:
    spawn_timer = 0
    # make a new enemy here (box 4)
```

<div class="fig">
<svg viewBox="0 0 300 92" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="DejaVu Sans Mono" font-size="11">
  <defs>
    <marker id="t1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#c0392b"/></marker>
  </defs>
  <rect x="6" y="14" width="34" height="28" rx="4" fill="#eef2ff" stroke="#222" stroke-width="1.5"/>
  <text x="23" y="33" text-anchor="middle">0</text>
  <rect x="46" y="14" width="34" height="28" rx="4" fill="#eef2ff" stroke="#222" stroke-width="1.5"/>
  <text x="63" y="33" text-anchor="middle">1</text>
  <rect x="86" y="14" width="34" height="28" rx="4" fill="#eef2ff" stroke="#222" stroke-width="1.5"/>
  <text x="103" y="33" text-anchor="middle">2</text>
  <text x="140" y="33" text-anchor="middle" font-size="14">. . .</text>
  <rect x="160" y="14" width="34" height="28" rx="4" fill="#eef2ff" stroke="#222" stroke-width="1.5"/>
  <text x="177" y="33" text-anchor="middle">40</text>
  <rect x="200" y="14" width="94" height="28" rx="4" fill="#fde2e0" stroke="#c0392b" stroke-width="2"/>
  <text x="247" y="33" text-anchor="middle" font-weight="bold" fill="#c0392b">41: SPAWN!</text>
  <path d="M247,42 L247,64 L23,64 L23,45" fill="none" stroke="#c0392b" stroke-width="2" marker-end="url(#t1)"/>
  <text x="135" y="82" text-anchor="middle" fill="#c0392b" font-weight="bold">back to 0, count again</text>
</svg>
</div>

Just like the counting game: count up every frame, and when you pass 40, an enemy runs in and you **start again from 0**.

| Change `40` to... | An enemy every... |
|---|---|
| `20` | third of a second: busy! |
| `40` | two thirds of a second |
| `60` | 1 second (60 frames = 1 s) |
| `120` | 2 seconds: relaxed |

<p class="formula">Smaller number = <b>more</b> enemies.</p>

</div>

<div class="card" markdown="1">

## 4. Make an enemy above the screen

```python
# above the loop
RED = (255, 60, 60)
enemies = []
enemy_size = 40
enemy_speed = 3

# UPDATE, inside the spawn if (box 3)
x = random.randint(0, WIDTH - enemy_size)
new_enemy = pygame.Rect(x, -enemy_size,
                        enemy_size, enemy_size)
enemies.append(new_enemy)
```

<div class="fig">
<svg viewBox="0 0 300 112" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="DejaVu Sans Mono" font-size="10">
  <defs>
    <marker id="s1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#27ae60"/></marker>
    <marker id="s2" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M10,0 L0,5 L10,10 z" fill="#27ae60"/></marker>
  </defs>
  <rect x="30" y="44" width="240" height="62" fill="#eef2ff" stroke="#222" stroke-width="2"/>
  <text x="200" y="100" fill="#555">the screen</text>
  <rect x="120" y="16" width="28" height="28" fill="#fde2e0" stroke="#c0392b" stroke-width="2" stroke-dasharray="4 3"/>
  <text x="154" y="30" fill="#c0392b">y = -40</text>
  <text x="154" y="41" fill="#555">(hidden, just above)</text>
  <line x1="32" y1="8" x2="240" y2="8" stroke="#27ae60" stroke-width="2" marker-start="url(#s2)" marker-end="url(#s1)"/>
  <line x1="30" y1="2" x2="30" y2="44" stroke="#888" stroke-dasharray="2 2"/>
  <line x1="242" y1="2" x2="242" y2="62" stroke="#888" stroke-dasharray="2 2"/>
  <text x="35" y="57">0</text>
  <text x="238" y="57" text-anchor="end">WIDTH - 40</text>
  <text x="34" y="80" fill="#27ae60" font-weight="bold">x can be anywhere</text>
  <text x="34" y="92" fill="#27ae60" font-weight="bold">on the green arrow</text>
</svg>
</div>

- **Why `-enemy_size`?** The enemy starts just **above** the screen, so it slides in smoothly instead of popping up.
- **Why `WIDTH - enemy_size`?** `x` is the **left** edge. If `x` was `WIDTH`, the enemy would be off the right side!

</div>

<div class="card" markdown="1">

## 5. Fall, clean up, draw

```python
# UPDATE
for enemy in enemies[:]:
    enemy.y = enemy.y + enemy_speed  # DOWN
    if enemy.top > HEIGHT:     # off the bottom?
        enemies.remove(enemy)  # tidy up

# DRAW, after fill
for enemy in enemies:
    pygame.draw.rect(screen, RED, enemy)
```

Down = **bigger** y, so we use **`+`**. Lasers go up, so they use **`-`**.

Remember `enemies[:]`: loop over a **copy** when you remove things (Cheat Sheet 3, box 11).

</div>

<div class="card" markdown="1">

## 6. `colliderect`: do two boxes overlap?

```python
laser.colliderect(enemy)     # True or False
```

<div class="fig">
<svg viewBox="0 0 300 100" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="DejaVu Sans Mono" font-size="10">
  <rect x="10" y="14" width="40" height="40" fill="#fde2e0" stroke="#c0392b" stroke-width="2"/>
  <rect x="68" y="34" width="10" height="30" fill="#fff3c4" stroke="#222" stroke-width="1.5"/>
  <text x="44" y="86" text-anchor="middle" font-weight="bold" fill="#555">False</text>
  <text x="44" y="98" text-anchor="middle" fill="#555">apart</text>

  <rect x="120" y="14" width="40" height="40" fill="#fde2e0" stroke="#c0392b" stroke-width="2"/>
  <rect x="155" y="34" width="10" height="30" fill="#fff3c4" stroke="#222" stroke-width="1.5"/>
  <text x="142" y="86" text-anchor="middle" font-weight="bold" fill="#27ae60">True</text>
  <text x="142" y="98" text-anchor="middle" fill="#27ae60">a bit overlaps</text>

  <rect x="226" y="14" width="40" height="40" fill="#fde2e0" stroke="#c0392b" stroke-width="2"/>
  <rect x="241" y="26" width="10" height="30" fill="#fff3c4" stroke="#222" stroke-width="1.5"/>
  <text x="246" y="86" text-anchor="middle" font-weight="bold" fill="#27ae60">True</text>
  <text x="246" y="98" text-anchor="middle" fill="#27ae60">right inside</text>
</svg>
</div>

The computer can't **see** the boxes. It compares their **edges**: left, right, top, bottom. `colliderect` does all that maths in one word.

<p class="formula"><code>a.colliderect(b)</code> = "Do box <b>a</b> and box <b>b</b> overlap?"</p>

</div>

<div class="card" markdown="1">

## 7. Hits! A loop inside a loop

```python
# UPDATE, after moving lasers and enemies
for laser in lasers[:]:
    for enemy in enemies[:]:
        if laser.colliderect(enemy):
            lasers.remove(laser)
            enemies.remove(enemy)
            score = score + 1
            print("Score:", score)
            break
```

For **every** laser, check **every** enemy. With 2 lasers and 3 enemies:

| Laser | Checks enemy... |
|---|---|
| laser 1 | A, B, C |
| laser 2 | A, **B: HIT!** stop (`break`) |

Watch the **indents**: 4 spaces for the first `for`, 8 for the second, 12 for the `if`, 16 inside the `if`.

</div>

<div class="card" markdown="1">

## 8. Why `break`?

When a laser hits, it is **used up**: we removed it. `break` means *"stop checking this laser, go to the next one."*

Without `break`, the loop keeps going. If the same laser also touches a **second** enemy, Python tries to remove it **again**:

```
ValueError: list.remove(x): x not in list
```

<p class="formula">One laser, one hit, then <code>break</code>.</p>

</div>

<div class="card" markdown="1">

## 9. Keep the score

```python
score = 0               # ABOVE the loop

score = score + 1       # on every hit (box 7)
print("Score:", score)  # shows in the Shell
```

`score = score + 1`: work out the right side first, then store it (just like `x = x - 6`).

| Hit | Right side | New `score` |
|---|---|---|
| 1st | `0 + 1` | `1` |
| 2nd | `1 + 1` | `2` |
| 3rd | `2 + 1` | `3` |

The score is in the **Shell** for now. Next session, it goes on the screen!

</div>

<div class="card" markdown="1">

## 10. Where does each line go?

```python
import pygame
import random             # NEW: at the top

enemies = []              # ABOVE the loop
enemy_size = 40
enemy_speed = 3
spawn_timer = 0
score = 0

while running:
    # 1. CHECK
    #   QUIT, SPACE = new laser
    # 2. UPDATE
    #   move ship, walls
    #   move lasers, remove
    #   spawn timer + new enemy   (box 3-4)
    #   move enemies, remove      (box 5)
    #   hits: laser vs enemy      (box 7)
    # 3. DRAW
    screen.fill(SPACE_BLUE)
    #   ship, lasers, enemies
    pygame.display.flip()
    clock.tick(60)
```

</div>

<div class="card" markdown="1">

## 11. Make it yours

- Change the spawn number and `enemy_speed`. Find a game that feels **fair**.
- **Random sizes:** inside the spawn `if`:

```python
size = random.randint(30, 70)
x = random.randint(0, WIDTH - size)
new_enemy = pygame.Rect(x, -size, size, size)
enemies.append(new_enemy)
```

- **Harder and harder:** every 5 points, the enemies get faster. Put this right after `score = score + 1`:

```python
if score % 5 == 0:
    enemy_speed = enemy_speed + 1
```

`%` gives the **remainder** after dividing. `10 % 5` is `0`, `7 % 5` is `2`. So `score % 5 == 0` is True at 5, 10, 15...

</div>

<div class="card" markdown="1">

## 12. Session 7 bugs

| What you see | Why | Fix |
|---|---|---|
| `NameError: name 'random' ...` | forgot the import | `import random` at the top |
| Enemies pop up half off the right side | `randint(0, WIDTH)` | `randint(0, WIDTH - enemy_size)` |
| No enemies ever come | `spawn_timer = 0` is inside the loop: reset every frame | move it above the loop |
| Enemies go **up** | `-` instead of `+` | `enemy.y + enemy_speed` |
| `ValueError: ... not in list` | no `break` after a hit | add `break` inside the `if` |
| Lasers fly **through** enemies | `enemy_speed` too big: they jump past each other in one frame | slow them down |
| A tidal wave of enemies! | spawn number too small | try `40` |
| Game gets slower and slower | no clean-up | `if enemy.top > HEIGHT:` remove |

</div>
