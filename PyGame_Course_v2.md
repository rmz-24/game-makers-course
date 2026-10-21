# 🎮 PyGame Formation v2 — Two Games, Real Art

**Audience:** Kids aged 10–16
**Duration:** 20 hours → 10 sessions × 2 hours
**Outcome:** Every student finishes with **two complete games** and knows how to use real image assets.

---

## 🗺️ The Three Blocks

| Block | Sessions | What happens |
|-------|----------|--------------|
| **1. Python + your first game** | 1–5 | Learn Python, build **Space Defender** with simple shapes |
| **2. Make it look real** | 6–7 | Replace shapes with **images**, add **animation** and parallax |
| **3. A second, harder game** | 8–10 | Build **Coin Quest**, a platformer with gravity and a camera |

Sessions 1–5 are the old 10-session course, paced twice as fast (two old sessions per new session). That frees five sessions for graphics and a second game — which is where the real "wow" lives.

| # | Session | New Python / PyGame | You end with |
|---|---------|---------------------|--------------|
| 1 | Python Basics | print, variables, input, int(), if/else, loops, functions | Guess the Number game |
| 2 | Window & Ship | game loop, colors, coordinates, draw.rect/polygon | Ship on screen |
| 3 | Move & Shoot | keyboard, boundaries, lists, KEYDOWN | Ship flies and fires |
| 4 | Enemies & Score | random, spawn timers, Rect, colliderect, text | A real game with a score |
| 5 | Lives & Game Over | lives, game states, sound, reset function | **Space Defender complete** |
| 6 | **Real Art** | image.load, convert_alpha, blit, parallax scrolling | The same game, with art |
| 7 | **Animation** | frame lists, animation timers, explosions | Everything moves |
| 8 | **Gravity** | velocity, gravity, jumping | A hero who jumps |
| 9 | **Platforms** | tile maps, per-axis collision, flip, run cycle | A real level |
| 10 | **Coins & Camera** | collectables, scrolling camera, win state | **Coin Quest complete** |

---

## 🎨 The Art: no downloads, no copyright

Run this once, at the start of Session 6:

```bash
python make_assets.py
```

It draws all 28 PNGs with PyGame itself into an `assets/` folder: ship (3 flame frames), alien (4 wobble frames), explosion (4 frames), laser, two star layers, hero (idle + 4-frame run + jump), grass/dirt tiles, spinning coin (4 frames), hills and clouds.

Nothing to download, nothing to license, and it works offline. **Kids can open any PNG in a paint program and repaint it** — the code will still load it. That's the best homework in the course.

---

# SESSIONS 1–5 — Space Defender

These are the previous course, two-at-a-time. See `PyGame_Course_Kids.md` for the full teaching notes; the code files are `session_01.py` … `session_05.py`.

| New session | Was | Concepts | Watch out for |
|---|---|---|---|
| 1 | old 1+2 | print, input, `int()`, if/else, while, functions | `input()` returns text, not numbers |
| 2 | old 3+4 | the game loop, RGB, coordinates | y grows **downwards** |
| 3 | old 5+6 | `get_pressed()`, lists, `KEYDOWN` | held key vs. single press |
| 4 | old 7+8 | `random`, spawn timer, `colliderect` | never edit a list you're looping over |
| 5 | old 9+10 | game states, sound, `reset_game()` | `global` inside the function |

**Pace note:** Session 1 covers a lot. If a group is slow, stop after the About Me card and start Session 2 with Guess the Number — you'll catch up in Session 3, which is lighter.

---

# 🧑‍🏫 SESSION 6 — Real Art (2h)

### 🎯 Goals
- Load a PNG with `pygame.image.load()`
- Understand `convert_alpha()`
- Replace every `draw.rect` with `blit`
- Build an endless scrolling background with **parallax**

### 🧠 Concepts

**1. Loading an image safely**
```python
import os

def load(name):
    path = os.path.join("assets", name)
    image = pygame.image.load(path)
    return image.convert_alpha()

ship_img = load("ship_0.png")
```
`os.path.join` builds `assets/ship_0.png` correctly on Windows, Mac and Linux. `convert_alpha()` keeps transparency *and* makes drawing much faster — forget it and the game crawls.

**2. Ask the image its size**
```python
player_width = ship_img.get_width()
```
Better than hard-coding `60`: change the art and the code still works.

**3. blit instead of draw**
```python
screen.blit(ship_img, (player_x, player_y))   # was draw.rect(...)
```

**4. The endless background trick**
```python
far_y = (far_y + 1) % HEIGHT
screen.blit(stars_far, (0, far_y))
screen.blit(stars_far, (0, far_y - HEIGHT))   # the copy above
```
Draw each layer **twice**, one directly above the other. As one slides off the bottom, its twin fills the gap. `%` wraps it forever.

**5. Parallax** — the far layer moves at 1px/frame, the near layer at 3. Slower = further away. Two numbers, and suddenly there's depth.

### 🕹️ Activity
Swap in the art, then let them break it: comment out `convert_alpha()` (transparency turns into black boxes), or set both star speeds equal (depth vanishes).

**Full code:** `session_06.py`

---

# 🧑‍🏫 SESSION 7 — Animation (2h)

### 🎯 Goals
- Understand that animation is just **a list of pictures**
- Cycle frames with a timer and `%`
- Add explosions that clean themselves up

### 🧠 Concepts

**1. An animation is a list**
```python
ship_frames = [load("ship_%d.png" % i) for i in range(3)]
```
A flip-book. Nothing more.

**2. One timer for the whole game**
```python
anim_timer = anim_timer + 1
if anim_timer >= ANIM_SPEED:
    anim_timer = 0
    anim_frame = anim_frame + 1
```
At 60fps, changing picture every frame is a blur. `ANIM_SPEED = 6` gives 10 changes/second — right for a flickering engine.

**3. `%` keeps you inside the list**
```python
pic = ship_frames[anim_frame % len(ship_frames)]
```
`anim_frame` climbs forever; `%` folds it back to 0,1,2,0,1,2… It can never crash with an index error. This one line is worth ten minutes on the board.

**4. Explosions that delete themselves**
```python
booms.append([x, y, 0])          # [x, y, which_frame]

for boom in booms[:]:
    boom[2] = boom[2] + 0.25     # count up slowly
    if boom[2] >= len(boom_frames):
        booms.remove(boom)       # finished -> gone

screen.blit(boom_frames[int(boom[2])], (boom[0], boom[1]))
```
The `0.25` makes each picture last 4 frames. `int()` turns `2.75` into `2` to pick a picture. Same "remove what you don't need" habit as the lasers.

### 🕹️ Activity
Set `ANIM_SPEED = 1` (seizure engine), then `30` (slideshow), then find what feels right. Change `0.25` to `0.05` for a slow-motion explosion.

**Full code:** `session_07.py`

---

# 🧑‍🏫 SESSION 8 — Gravity (2h)

> **New game!** Space Defender is finished. Now: **Coin Quest**, a platformer.

### 🎯 Goals
- Understand **velocity**
- Implement gravity (it's two lines)
- Jump, and only when standing on something

### 🧠 Concepts

**1. Velocity = how fast you're moving right now**
```python
hero_vy = 0     # up/down speed. NEGATIVE is up!
```

**2. Gravity, the whole trick**
```python
hero_vy = hero_vy + GRAVITY   # 1) fall a bit faster than last frame
hero_y  = hero_y  + hero_vy   # 2) move by that speed
```
That's it. Gravity is "add a small number to your falling speed, every frame." Kids expect something enormous. Watching two lines produce a real arc is the best moment in the course.

**3. Jumping = one shove upwards**
```python
JUMP_POWER = -15
if event.key == pygame.K_SPACE and on_ground:
    hero_vy = JUMP_POWER
```
Negative because up is negative. Gravity immediately starts eating it: -15, -14.2, -13.4… → 0 at the peak → positive → falling. The arc is *emergent*, nobody programmed a curve.

**4. `on_ground` stops infinite flying**
```python
on_ground = False
if hero_y + hero_h >= GROUND_Y:
    hero_y = GROUND_Y - hero_h   # feet exactly on the grass
    hero_vy = 0                  # stop falling
    on_ground = True
```

> **⚠️ Sessions 9–10 need one more trick.** Session 8's ground is flat, so
> this simple check is enough. But once there are real platforms, gravity
> makes the hero sink ~1px and snap back *every single frame* — so
> `on_ground` flickers true/false/true/false. The result: the jump only
> works about half the time, and the jump picture flashes while the hero is
> just standing there. The fix is **"coyote time"** — after touching the
> ground, keep `on_ground` true for a few frames:
> ```python
> if landed:
>     ground_timer = 6            # frames of grace
> elif ground_timer > 0:
>     ground_timer = ground_timer - 1
> on_ground = ground_timer > 0
> ```
> Real games (Mario, Celeste) all do this — it's also why you can still jump
> a split-second *after* running off a ledge. Sessions 9 and 10 already
> include it.

**Full code:** `session_08.py`

---

# 🧑‍🏫 SESSION 9 — Platforms (2h)

### 🎯 Goals
- Build a level from a **text map**
- Collide with tiles **one axis at a time**
- Flip a sprite and run an animation

### 🧠 Concepts

**1. Levels are text**
```python
LEVEL = [
    "..........GGG.......",
    "....GGG.............",
    "GGGGGGGGGGGGGGGGGGGG",
]
```
`G` = grass, `D` = dirt, `.` = air. Change a dot to a G and a platform appears. Kids design levels immediately, no editor needed.

**2. Convert once, not every frame**
```python
for row_number, row in enumerate(LEVEL):
    for col_number, letter in enumerate(row):
        if letter in ("G", "D"):
            solids.append(pygame.Rect(col_number*TILE, row_number*TILE, TILE, TILE))
```
Do this at startup. Re-reading letters 60×/second would be slow.

**3. 🔑 THE GOLDEN RULE — one axis at a time**
```python
# 1) move sideways, fix sideways
hero_x += move_x
for block in solids:
    if hero_rect.colliderect(block):
        if move_x > 0: hero_rect.right = block.left
        elif move_x < 0: hero_rect.left = block.right

# 2) THEN move up/down, fix up/down
hero_vy += GRAVITY
hero_y += hero_vy
for block in solids:
    if hero_rect.colliderect(block):
        if hero_vy > 0:
            hero_rect.bottom = block.top    # land
            on_ground = True
        elif hero_vy < 0:
            hero_rect.top = block.bottom    # bonk
        hero_vy = 0
```
This is the hardest idea in the course, and worth every minute. Move both axes at once and you can't tell *which* direction caused the overlap — you get sticky walls and jitter. Separate them and each fix is obvious.

**4. One drawing, both directions**
```python
if not facing_right:
    pic = pygame.transform.flip(pic, True, False)
```

**5. The right picture for the right state**
```python
if not on_ground:      pic = hero_frames[5]                  # jumping
elif move_x != 0:      pic = hero_frames[1 + anim_frame % 4] # running
else:                  pic = hero_frames[0]                  # idle
```

### 🕹️ Activity
Everyone designs their own level by editing the letters. Then break the golden rule — merge the two collision passes — and watch the hero stick to walls.

**Full code:** `session_09.py`

---

# 🧑‍🏫 SESSION 10 — Coins & Camera (2h)

### 🎯 Goals
- Add collectables
- Make a **camera** follow the hero
- Add a win condition — then show off

### 🧠 Concepts

**1. Coins live in the map too** (`c` in `LEVEL`), collected with the same `colliderect` they already know.

**2. 🔑 The camera is a lie**
```python
camera_x = hero_x - WIDTH // 2       # keep hero centred
if camera_x < 0: camera_x = 0        # don't show past the edges
if camera_x > LEVEL_WIDTH - WIDTH:
    camera_x = LEVEL_WIDTH - WIDTH

screen.blit(img, (x - camera_x, y))  # EVERY draw subtracts camera_x
```
There is no camera. **We move the world instead.** Every single draw subtracts `camera_x`. That's the entire concept — and it's how most 2D games actually do it.

**3. Only draw what's visible**
```python
if -TILE <= x - camera_x <= WIDTH:
    screen.blit(img, (x - camera_x, y))
```
Skip off-screen tiles. Real optimisation, one line.

**4. Parallax again** — the clouds move at `camera_x * 0.3`, so they drift slower than the ground. Same trick as the stars in Session 6, now horizontal.

**5. Winning**
```python
if score == TOTAL_COINS:
    won = True
```

### 🕹️ Activity
**Showcase.** Everyone designs a final level, then plays each other's. Two games, side by side, both theirs.

**Full code:** `session_10.py`

---

## 🎓 Where to go next

- **Space Defender:** enemy types worth different points, power-ups, levels that speed up, a high score saved to a file
- **Coin Quest:** moving platforms (`platform_x += speed`), enemies to dodge, a timer, multiple levels, double-jump (count your jumps!)
- **Both:** a start menu, better art (repaint the PNGs!), music

Everything above uses only what they already know.

## 🧰 Instructor notes

- **The pace doubled.** Sessions 1–5 cover two old sessions each. Watch for stragglers and use the checkpoint files to catch them up.
- **Session 6 needs `assets/`.** Run `python make_assets.py` before class and check it worked.
- **Session 8 is the best lesson.** Gravity in two lines genuinely surprises them. Don't rush it.
- **Session 9 is the hardest.** If one thing overruns, let it be this. The golden rule matters more than finishing the run cycle.
- **They type every line.** The typos are the curriculum.
- Every session ends with a **file that runs**. Nobody goes home with something broken.
