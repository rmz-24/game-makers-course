# My Python Cheat Sheet 3: Sessions 5-6

<p class="sub">Name: ______________________ &nbsp;·&nbsp; Move the ship with the keys, then shoot lasers.</p>

<div class="card" markdown="1">

## 1. The game loop has 3 jobs

<div class="fig">
<svg viewBox="0 0 300 120" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="DejaVu Sans Mono" font-size="11">
  <defs>
    <marker id="l1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#222"/></marker>
  </defs>
  <rect x="6" y="20" width="84" height="46" rx="6" fill="#fde2e0" stroke="#222" stroke-width="2"/>
  <text x="48" y="40" text-anchor="middle" font-weight="bold">1. CHECK</text>
  <text x="48" y="56" text-anchor="middle" font-size="9.5">what happened?</text>
  <rect x="108" y="20" width="84" height="46" rx="6" fill="#fff3c4" stroke="#222" stroke-width="2"/>
  <text x="150" y="40" text-anchor="middle" font-weight="bold">2. UPDATE</text>
  <text x="150" y="56" text-anchor="middle" font-size="9.5">move things</text>
  <rect x="210" y="20" width="84" height="46" rx="6" fill="#c8f7da" stroke="#222" stroke-width="2"/>
  <text x="252" y="40" text-anchor="middle" font-weight="bold">3. DRAW</text>
  <text x="252" y="56" text-anchor="middle" font-size="9.5">show them</text>
  <line x1="90" y1="43" x2="106" y2="43" stroke="#222" stroke-width="2" marker-end="url(#l1)"/>
  <line x1="192" y1="43" x2="208" y2="43" stroke="#222" stroke-width="2" marker-end="url(#l1)"/>
  <path d="M252,66 L252,92 L48,92 L48,68" fill="none" stroke="#c0392b" stroke-width="2" marker-end="url(#l1)"/>
  <text x="150" y="110" text-anchor="middle" fill="#c0392b" font-weight="bold">again! 60 times a second</text>
</svg>
</div>

- **CHECK:** the X button, a key **tap** (box 8).
- **UPDATE:** move the ship, move the lasers. **New today!**
- **DRAW:** `fill`, shapes, `flip()`.

One trip round the loop is called a **frame**.

</div>

<div class="card" markdown="1">

## 2. Speed = steps per frame

```python
player_speed = 6     # above the loop
```

Every frame the ship moves **6 pixels**. 60 frames a second = **360 pixels a second**.

| `player_speed` | Crossing the screen | Feels... |
|---|---|---|
| `3` | about 4 seconds | slow |
| `6` | about 2 seconds | good |
| `12` | about 1 second | fast! |
| `100` | 7 frames | jumpy: it **teleports** |

Small steps, many times a second = **smooth gliding**. Like a flip book!

</div>

<div class="card" markdown="1">

## 3. Held keys: `get_pressed()`

```python
# UPDATE, inside the loop
keys = pygame.key.get_pressed()
if keys[pygame.K_LEFT]:
    player.x = player.x - player_speed
if keys[pygame.K_RIGHT]:
    player.x = player.x + player_speed
```

`get_pressed()` answers: **"Which keys are held down RIGHT NOW?"** Hold a key for 1 second = 60 small steps.

| Key | Name |
|---|---|
| arrows | `K_LEFT` `K_RIGHT` `K_UP` `K_DOWN` |
| letters | `K_a` `K_d` `K_w` `K_s` (small letter!) |
| space | `K_SPACE` |
| left Shift | `K_LSHIFT` |

<p class="formula"><code>K_LEFT</code> is <b>BIG</b> letters. <code>K_a</code> is a <b>small</b> letter.</p>

</div>

<div class="card" markdown="1">

## 4. How does `x = x - 6` move me?

```python
player.x = player.x - player_speed
```

Python works out the **right side first**, then stores the answer on the left.

| Frame | Right side | New `player.x` |
|---|---|---|
| 1 | `370 - 6` | `364` |
| 2 | `364 - 6` | `358` |
| 3 | `358 - 6` | `352` |

Smaller x = further **left** ←. Bigger x = further **right** →.

</div>

<div class="card" markdown="1">

## 5. Walls: stay on the screen

<div class="fig">
<svg viewBox="0 0 300 95" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="DejaVu Sans Mono" font-size="10">
  <defs>
    <marker id="w1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#27ae60"/></marker>
  </defs>
  <rect x="40" y="18" width="220" height="56" fill="#eef2ff" stroke="#222" stroke-width="2"/>
  <rect x="22" y="44" width="40" height="22" fill="none" stroke="#c0392b" stroke-width="2" stroke-dasharray="4 3"/>
  <text x="2" y="90" fill="#c0392b" font-weight="bold">left = -18</text>
  <rect x="40" y="44" width="40" height="22" fill="#c8f7da" stroke="#222" stroke-width="2"/>
  <line x1="2" y1="55" x2="18" y2="55" stroke="#27ae60" stroke-width="2.5" marker-end="url(#w1)"/>
  <text x="86" y="59" fill="#27ae60" font-weight="bold">put back at 0</text>
  <text x="36" y="12">0</text>
  <text x="240" y="12">WIDTH</text>
  <text x="168" y="40" fill="#555">the screen</text>
</svg>
</div>

```python
# UPDATE, right after moving
if player.left < 0:
    player.left = 0
if player.right > WIDTH:
    player.right = WIDTH
```

Say it out loud: *"If the left edge goes past 0, put it back at 0."*

Up and down too? Use `player.top < 0` and `player.bottom > HEIGHT`.

</div>

<div class="card" markdown="1">

## 6. Make it yours: Session 5

**Up and down:** copy the left/right lines, use `K_UP` / `K_DOWN` and change **y**. Remember: up = **smaller** y.

**Two keys do the same thing** with `or`:

```python
if keys[pygame.K_LEFT] or keys[pygame.K_a]:
    player.x = player.x - player_speed
```

**Turbo:** hold Shift to go twice as fast.

```python
speed = player_speed
if keys[pygame.K_LSHIFT]:
    speed = player_speed * 2
# then move with speed, not player_speed
```

</div>

<div class="card" markdown="1">

## 7. Session 5 bugs

| What you see | Why | Fix |
|---|---|---|
| `AttributeError: ... 'K_left'` | wrong capitals | `K_LEFT` |
| The controls are **back to front** | `+` and `-` swapped | left = `-`, right = `+` |
| The ship flies off the screen | a wall is missing | add both wall `if`s |
| `SyntaxError` on an `if` | `=` instead of `==`, or no `:` | `if a == b:` |
| The ship doesn't move | `get_pressed()` is outside the loop | indent it inside `while` |

</div>

<div class="card" markdown="1">

## 8. Held or tapped?

| | **Held** | **Tapped** |
|---|---|---|
| Code | `get_pressed()` | `KEYDOWN` event |
| How often | every frame the key is down | **once** per press |
| Where | UPDATE | CHECK (the `for event` loop) |
| Use it to | move, steer | shoot, jump |

```python
for event in pygame.event.get():
    if event.type == pygame.QUIT:
        running = False
    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_SPACE:
            lasers.append(...)  # box 10
```

`event.key` tells you **which** key was tapped.

</div>

<div class="card" markdown="1">

## 9. A list holds many things

```python
lasers = []               # empty list
lasers.append(new_laser)  # add at the END
lasers.remove(laser)      # take one away
len(lasers)               # how many?
```

<div class="fig">
<svg viewBox="0 0 300 78" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="DejaVu Sans Mono" font-size="10">
  <defs>
    <marker id="p1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#27ae60"/></marker>
  </defs>
  <text x="2" y="38" font-size="11" font-weight="bold">lasers</text>
  <text x="54" y="38" font-size="16">[</text>
  <rect x="66" y="20" width="44" height="26" fill="#fff3c4" stroke="#222" stroke-width="1.5"/>
  <text x="88" y="37" text-anchor="middle">laser</text>
  <rect x="116" y="20" width="44" height="26" fill="#fff3c4" stroke="#222" stroke-width="1.5"/>
  <text x="138" y="37" text-anchor="middle">laser</text>
  <rect x="166" y="20" width="44" height="26" fill="#fff3c4" stroke="#222" stroke-width="1.5"/>
  <text x="188" y="37" text-anchor="middle">laser</text>
  <rect x="216" y="20" width="44" height="26" fill="none" stroke="#27ae60" stroke-width="1.5" stroke-dasharray="4 3"/>
  <text x="238" y="37" text-anchor="middle" fill="#27ae60">new</text>
  <text x="264" y="38" font-size="16">]</text>
  <path d="M238,72 L238,50" stroke="#27ae60" stroke-width="2" marker-end="url(#p1)"/>
  <text x="140" y="70" fill="#27ae60" font-weight="bold">append</text>
  <text x="140" y="14" fill="#555">len(lasers) is 3</text>
</svg>
</div>

Like a row of cards on the table. `[]` with nothing inside = an empty table.

</div>

<div class="card" markdown="1">

## 10. Fire! Make a laser at the nose

```python
# above the loop
YELLOW = (255, 255, 0)
lasers = []
laser_speed = 9

# CHECK: inside the K_SPACE if (box 8)
new_laser = pygame.Rect(player.centerx - 3,
                        player.top - 25, 6, 18)
lasers.append(new_laser)
```

<div class="fig">
<svg viewBox="0 0 300 100" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="DejaVu Sans Mono" font-size="10">
  <rect x="147" y="10" width="6" height="18" fill="#f1c40f" stroke="#222" stroke-width="1"/>
  <polygon points="110,58 190,58 150,33" fill="#7ee2a8" stroke="#222" stroke-width="2"/>
  <rect x="110" y="58" width="80" height="34" fill="#c8f7da" stroke="#222" stroke-width="2"/>
  <text x="130" y="80" font-weight="bold">player</text>
  <text x="160" y="20">6 wide, 18 tall</text>
  <text x="2" y="20">centerx - 3</text>
  <line x1="70" y1="17" x2="144" y2="17" stroke="#888" stroke-dasharray="3 3"/>
  <text x="200" y="44">top - 25</text>
  <text x="200" y="56" fill="#555">(the nose tip)</text>
</svg>
</div>

`- 3` is half the laser's width, so the laser sits in the **middle** of the nose.

</div>

<div class="card" markdown="1">

## 11. Move them, clean them up

```python
# UPDATE
for laser in lasers[:]:
    laser.y = laser.y - laser_speed  # UP
    if laser.bottom < 0:     # off the top?
        lasers.remove(laser) # tidy up

# DRAW, after fill
for laser in lasers:
    pygame.draw.rect(screen, YELLOW, laser)
```

**`lasers[:]` is a COPY of the list.** Walk along the copy, take away from the real list. Then you never lose your place.

<p class="formula">Removing things? Loop over a <b>copy</b>: <code>for laser in lasers[:]:</code></p>

**Why remove them?** If not, the list grows forever and the game gets slower and slower.

</div>

<div class="card" markdown="1">

## 12. Where does each line go?

```python
lasers = []               # ABOVE the loop
laser_speed = 9

while running:
    # 1. CHECK
    for event in pygame.event.get():
        # QUIT ...
        # KEYDOWN + K_SPACE: append
    # 2. UPDATE
    keys = pygame.key.get_pressed()
    # move ship, walls
    # for laser in lasers[:]: move, remove
    # 3. DRAW
    screen.fill(SPACE_BLUE)
    # ship, then: for laser in lasers: draw
    pygame.display.flip()
    clock.tick(60)
```

</div>

<div class="card" markdown="1">

## 13. Make it yours: Session 6

- Change `laser_speed`, the colour, fat or skinny lasers.
- `print(len(lasers))` in the loop. Does the number go down again?
- **Double shot:** two lasers, one at each wing: `player.left` and `player.right - 6`.
- **Cooldown:** no more than one laser every 15 frames.

```python
shoot_timer = 0                # above loop
shoot_timer = shoot_timer + 1  # UPDATE
# CHECK, inside the K_SPACE if:
if shoot_timer > 15:
    lasers.append(new_laser)
    shoot_timer = 0
```

</div>

<div class="card" markdown="1">

## 14. Session 6 bugs

| What you see | Why | Fix |
|---|---|---|
| A solid yellow **beam** | used `get_pressed()` for SPACE | use `KEYDOWN` |
| Lasers appear but don't move | no move loop in UPDATE | add box 11 |
| Some lasers freeze or skip | `for laser in lasers:` while removing | use `lasers[:]` |
| `len(lasers)` only goes up | no clean-up | `if laser.bottom < 0:` remove |
| Lasers come out of the wrong place | x and y mixed up in the `Rect` | `Rect(x, y, width, height)` |
| Only one laser at a time | `lasers = []` is inside the loop: emptied every frame | move it above the loop |
| `NameError: name 'lasers' ...` | the list was never made | `lasers = []` above the loop |

</div>
