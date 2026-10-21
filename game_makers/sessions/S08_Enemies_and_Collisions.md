# Session 8: Enemies & Collisions 👾

**Time:** 2 h · **Answer file:** `code/s08_enemies.py` · **Catch-up starter:** `code/s08_enemies_starter.py`
**New ideas (3):** random spawning · a timer that counts frames · collisions (`colliderect`)

## 🎯 Mission
Enemies fall from the sky at random places. Your lasers destroy them. Every hit scores a point.

## 🧰 Before class
- Two pieces of coloured card (~10 × 10 cm): "laser" and "enemy".
- A sand timer or a phone stopwatch. A die.

## ⏱️ Plan

| Min | Block |
|---|---|
| 0-10 | Warm-up: shoot lasers. "What does `lasers[:]` do?" |
| 10-25 | **Unplugged: overlapping boxes & the spawn counter** |
| 25-45 | Build 1: enemies spawn and fall |
| 45-55 | Break |
| 55-85 | Build 2: hits |
| 85-105 | Make it yours: make it harder |
| 105-115 | Break it on purpose |
| 115-120 | Show me |

## 🧠 Unplugged

**Collision with cards (5 min).** Two children each hold a card (a Rect). They move slowly towards each other. Shout **"HIT!"** the moment the cards *touch or overlap*. Ask: *"How does the computer know? It can't see."* It compares the edges: is A's right edge past B's left edge, *and* A's left before B's right, *and* the same up/down? `colliderect` does all that maths in one word.

**The spawn counter (5 min).** One child counts out loud "1, 2, 3 ... 40" and on **40**, a classmate runs in as an enemy from a random doorway (roll a die to choose which). Then the counter restarts from 0. That is `spawn_timer`. In a game, "40 frames" is a bit under a second (60 frames = 1 s).

**Random (5 min).** Roll the die. "Could I predict it?" That's `random.randint`.

## 🛠️ Guided build

Save As `enemies.py` from Session 7.

### Step 1: set up the box of enemies
```python
import random          # at the very top

enemies = []
enemy_size = 40
enemy_speed = 3
spawn_timer = 0
score = 0
RED = (255, 60, 60)
```

### Step 2: spawn on a timer (UPDATE)
```python
    spawn_timer = spawn_timer + 1
    if spawn_timer > 40:
        spawn_timer = 0
        x = random.randint(0, WIDTH - enemy_size)
        enemies.append(pygame.Rect(x, -enemy_size, enemy_size, enemy_size))
```
They start just **above** the screen (`-enemy_size`). `WIDTH - enemy_size` keeps them from spawning half off the right edge.

### Step 3: fall and clean up
```python
    for enemy in enemies[:]:
        enemy.y = enemy.y + enemy_speed
        if enemy.top > HEIGHT:
            enemies.remove(enemy)
```
Same pattern as lasers! Draw them in DRAW with `pygame.draw.rect(screen, RED, enemy)`.
▶ Red boxes rain down.

### Step 4: hits!
```python
    for laser in lasers[:]:
        for enemy in enemies[:]:
            if laser.colliderect(enemy):
                lasers.remove(laser)
                enemies.remove(enemy)
                score = score + 1
                print("Score:", score)
                break
```
- A loop **inside** a loop: for every laser, check every enemy.
- `break` = "stop checking this laser: it's already used up". Delete `break` to see why we need it. (`ValueError`: a laser can't be removed twice.)
- `print` shows the score in the Shell for now. Next session puts it on the screen.

Compare with `code/s08_enemies.py`.

## 🌟 Make it yours
- ⭐ Change the spawn rate and the enemy speed. Find a speed that feels fair.
- ⭐⭐ Make enemies different sizes at random (`random.randint(30, 70)`), or random speeds.
- ⭐⭐⭐ Make the game get harder: every time `score` goes up by 5, make `enemy_speed` bigger. (Careful: use an `if score % 5 == 0`.)

## 💥 Break it on purpose
| Break it | What happens |
|---|---|
| `spawn_timer > 4` | An enemy tidal wave |
| `enemy_speed = 60` | Lasers pass through enemies without a hit! (Laser 18 tall + enemy 40 tall = 58 px of overlap, but together they now close 69 px per frame, so they can swap places in one frame without ever overlapping.) |
| Remove `break` | `ValueError: list.remove(x): x not in list` |
| Remove the off-screen cleanup | Fine at first, slower and slower over minutes |

## ✅ Show me
- [ ] Enemies fall from random places; lasers destroy them; Shell shows the score.
- [ ] Can explain `spawn_timer` using the counting demo.
- [ ] Can say what `colliderect` answers ("True if two boxes overlap").

## 🧑‍🏫 Teacher notes
- **If someone falls behind:** catch-up starter `s08_enemies_starter.py` has three blanks (frames, `colliderect`, `+`). Their win: tune the speed and the spawn rate until the game feels fair.
- **Stretch (for anyone ahead):** have them make the *enemy hit the player* now (Session 9 content), or add a second enemy type.
- **Common stumbles:** `random.randint(0, WIDTH)` without subtracting size, nested-loop indentation, `break` misplaced.
- Tunnelling (fast things jumping over each other) is a real game-dev idea; mention it, don't solve it.

## 📇 Cheat card
```
import random
random.randint(1, 6)           random whole number
spawn_timer = spawn_timer + 1  count frames, then reset to 0
a.colliderect(b)               do two boxes overlap?
break                          stop the inner loop
```
