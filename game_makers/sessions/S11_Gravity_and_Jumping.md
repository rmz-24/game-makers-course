# Session 11: Gravity & Jumping 🦘

**Time:** 2 h · **Answer file:** `code/s11_gravity.py` · **Catch-up starter:** `code/s11_gravity_starter.py`
**New ideas (3):** velocity · gravity (two lines!) · jumping only from the ground

> **New game!** Space Defender is finished. Now: **Coin Quest**, a platformer. A new project, a new file, and a new hero.

## 🎯 Mission
Make a hero fall, land and **jump**, using nothing but addition. Gravity is two lines of code.

## 🧰 Before class
- A tennis ball or paper ball. Masking tape.
- A big staircase or tape "steps" on the floor.
- Optional: a stopwatch.

## ⏱️ Plan

| Min | Block |
|---|---|
| 0-10 | Warm-up: Space Defender showcase round-up. "What's one thing you'd add?" |
| 10-25 | **Unplugged: the ball & the staircase of speeds** |
| 25-45 | Build 1: a standing hero and the ground |
| 45-55 | Break |
| 55-85 | Build 2: gravity, then the jump |
| 85-105 | Make it yours: tune the feel |
| 105-115 | Break it on purpose: the moon and the anvil |
| 115-120 | Show me |

## 🧠 Unplugged: the staircase of speeds (15 min)
1. **Throw a ball straight up.** Where is it going fast? Right after the throw. Where does it stop for a moment? At the top. Then it speeds up *down*. Nobody programmed a curve: **gravity just changes the speed a little every moment.**
2. **The staircase of speeds.** A child stands at the top of the floor staircase. On each beat of the clock, they take a step **one bigger than the last**: 1 step, 2 steps, 3 steps, 4... They are speeding up. The *amount of speed-up* each beat is gravity (here: +1). **Velocity** = how many steps *this* beat.
3. Now the jump: start by taking a big step **up** (-16) and each beat, add +1 to the step: -16, -15, -14 ... 0 at the top ... +1, +2... falling. Down is positive, so up is negative.

## 🛠️ Guided build

New file `gravity.py`. Start from the Session 4 structure (window, loop) or copy `code/s11_gravity.py` and delete from the middle. (Setup lines: `pygame.init()`, window, `clock`, the `load` function from Session 9.)

### Step 1: the hero and the ground
```python
hero_frames = [load("hero_%d.png" % i) for i in range(6)]
bg_hills = load("bg_hills.png")
grass_img = load("tile_grass.png")
dirt_img = load("tile_dirt.png")

GROUND_Y = 520
hero = hero_frames[0].get_rect(midbottom=(200, GROUND_Y))
hero_speed = 5
```
DRAW:
```python
    screen.blit(bg_hills, (0, 0))
    for x in range(0, WIDTH, 40):
        screen.blit(grass_img, (x, GROUND_Y))
        screen.blit(dirt_img, (x, GROUND_Y + 40))
    screen.blit(hero_frames[0], hero)
```
Add left/right movement and walls from Session 5.

### Step 2: velocity
```python
hero_vy = 0          # up/down speed. NEGATIVE is UP!
GRAVITY = 1
```

### Step 3: THE gravity (UPDATE). The best two lines of the course
```python
    hero_vy = hero_vy + GRAVITY     # 1) fall a bit faster than last frame
    hero.y = hero.y + hero_vy       # 2) move by that speed
```
▶ The hero falls through the floor. We haven't told the ground to stop it yet.

### Step 4: the floor
```python
    on_ground = False
    if hero.bottom >= GROUND_Y:
        hero.bottom = GROUND_Y     # feet exactly on the grass
        hero_vy = 0                # stop falling
        on_ground = True
```
Add `on_ground = False` above the loop too. ▶ Drop the hero from the top of the screen by starting `hero.y = 0`.

### Step 5: jump
`JUMP_POWER = -16`. In CHECK:
```python
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_SPACE, pygame.K_UP) and on_ground:
                hero_vy = JUMP_POWER
```
One big shove **up** (negative). Gravity then eats it: -16, -15, -14 ... 0 at the top, then down. The arc is **emergent**: nobody drew a curve.
The `and on_ground` stops infinite mid-air jumping.

Show the picture: `if on_ground: hero_frames[0] else: hero_frames[5]`. Compare with `code/s11_gravity.py`.

## 🌟 Make it yours
- ⭐ Tune `JUMP_POWER` and `GRAVITY` for the *feel* you want: floaty, snappy, heavy.
- ⭐⭐ Add left/right facing with `pygame.transform.flip`, or a second, higher "super jump" key.
- ⭐⭐⭐ **Double jump:** count jumps (`jumps_left = 2`, reset on the ground). Or variable jump height: if the key is released early, cut `hero_vy` in half.

## 💥 Break it on purpose
| Try | What you see |
|---|---|
| `GRAVITY = 0` | The hero floats away forever |
| `GRAVITY = 3` | Anvil! Short, hard drop and tiny jump |
| `JUMP_POWER = -30` | Rocket hero |
| Delete `and on_ground` | Jump in mid-air forever: flying! |
| `GRAVITY = 0.2` | Moon! The jump goes way up (and off the top of the screen), and the fall looks stepped, because a `Rect` only holds whole numbers and rounds off tiny movements. (A good "why" for fast finishers. Keep gravity a whole number.) |

## ✅ Show me
- [ ] Hero falls, lands on the grass, jumps with SPACE, and cannot jump in mid-air.
- [ ] Can explain: "Why is the jump power *negative*?" and "What does gravity add each frame?"
- [ ] Tuned the numbers and can describe what they did.

## 🧑‍🏫 Teacher notes
- **Give this session room.** It gets the biggest reaction of the whole course.
- **If someone falls behind:** catch-up starter `s11_gravity_starter.py` (4 blanks: GRAVITY value, JUMP_POWER, `+`, `+`). If time is short, do jumping and leave flipping as a ⭐⭐.
- **Stretch (for anyone ahead):** push on the arc: record `hero.y` each frame and plot it, or show that the jump height is roughly `JUMP_POWER² / 2` (128 px for -16, gravity 1). The real jump is 120 px, because gravity slows the hero before the first move.
- **Why whole numbers?** A `Rect` stores integer positions. The original course used gravity 0.8 and needed a patch ("coyote time") for a flickering `on_ground` flag that its notes blamed on tiny fractional sinking into the floor. With whole numbers this version stays steady: standing still, `on_ground` is `True` on every single frame (tested). This is a teaching gift: *choose numbers that fit your tools.* ("Coyote time" is a ⭐⭐⭐ bonus in Session 12.)
- **Common stumbles:** `hero_vy = 0` in the loop (gravity resets every frame), forgetting `on_ground = False` before the check, checking the floor *before* applying gravity.

## 📇 Cheat card
```
hero_vy = hero_vy + GRAVITY       speed changes a little each frame
hero.y = hero.y + hero_vy         position changes by the speed
if hero.bottom >= GROUND_Y:  land;  hero_vy = 0;  on_ground = True
jump: hero_vy = JUMP_POWER  (negative = up), only if on_ground
```
