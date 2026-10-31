# Session 5: Move the Ship 🕹️

**Time:** 2 h · **Answer file:** `code/s05_move_the_ship.py` · **Catch-up starter:** `code/s05_move_the_ship_starter.py`
**New ideas (2):** held keys (`get_pressed`) · staying on screen (boundaries)

*(Only two new ideas on purpose. This is the first session where kids make something move by themselves, and it deserves time.)*

## 🎯 Mission
Fly the ship left and right with the arrow keys, and stop it flying off the screen.

## 🧰 Before class
- Masking tape line on the floor, 8 steps long. A cardboard "ship" or a volunteer.

## ⏱️ Plan

| Min | Block |
|---|---|
| 0-10 | Warm-up: re-open the ship file. "What is `player.centerx`?" |
| 10-25 | **Unplugged: Human ship** |
| 25-45 | Build 1: move left and right |
| 45-55 | Break |
| 55-85 | Build 2: boundaries; speed experiments |
| 85-105 | Make it yours |
| 105-115 | Break it on purpose: remove the walls |
| 115-120 | Show me |

## 🧠 Unplugged
**Human ship.** One child stands on the taped line (the ship). The teacher shouts commands, **one step per beat**: `LEFT`, `LEFT`, `RIGHT`. That is **UPDATE** in the game loop: each frame, change the position by a tiny step.
Then: "What happens at the end of the line?" The child falls off the world! **We must tell the ship where it must stop.** Count: speed 1 step per beat vs 2 steps per beat = `player_speed`.

## 🛠️ Guided build

Save As `move_the_ship.py` (from your Session 4 file). Remove the enemy and the laser for now.

### Step 1: the speed
Above the loop:
```python
player_speed = 6
```

### Step 2: read the keyboard (UPDATE phase)
```python
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player.x = player.x - player_speed
    if keys[pygame.K_RIGHT]:
        player.x = player.x + player_speed
```
`get_pressed()` = "which keys are held down *right now*?". The loop runs 60 times a second, so a held key = 60 tiny steps = smooth gliding.
▶ Fly! Then fly off the edge...

### Step 3: walls
```python
    if player.left < 0:
        player.left = 0
    if player.right > WIDTH:
        player.right = WIDTH
```
Read it aloud: *"If the left edge goes past 0, put it back at 0."*

### Step 4: shape follows the Rect
Your nose polygon uses `player.left`, `.right`, `.centerx`, `.top`, so the whole ship moves with the box. Compare with `code/s05_move_the_ship.py`.

## 🌟 Make it yours
- ⭐ Change `player_speed` until it feels right (3, 6, 12?).
- ⭐⭐ Let the ship also fly **up and down** (`K_UP`, `K_DOWN`, and `player.top` / `player.bottom` walls).
- ⭐⭐⭐ Add `A` and `D` as alternative keys: `if keys[pygame.K_LEFT] or keys[pygame.K_a]:`. Make Shift-held double the speed.

## 💥 Break it on purpose
1. Delete the wall `if` lines. Fly off. Where did the ship go? (x became negative: it's off-screen.)
2. Swap `-` and `+`. Controls reversed.
3. Set `player_speed = 100`. Why is it jumpy? (It teleports; 100 steps per frame is too coarse.)

## ✅ Show me
- [ ] Ship moves smoothly with arrows and stops at both walls.
- [ ] Can explain why `player.x = player.x - player_speed` moves left.
- [ ] Can say what `get_pressed()` returns, in their own words.

## 🧑‍🏫 Teacher notes
- **If someone falls behind:** they can use `s05_move_the_ship_starter.py` (two blanks: which key, which sign). Hint cards are in the file header.
- **Stretch (for anyone ahead):** add acceleration (`player_vx += 1`, friction `*= 0.9`). It's the foundation of the Session 11 physics.
- **Common stumbles:** `K_LEFT` vs `K_left` (case!), `if` with only one `=`, forgetting a wall.
- If a laptop has a **numeric keypad** or international layout, test the arrow keys first.

## 📇 Cheat card
```
keys = pygame.key.get_pressed()
if keys[pygame.K_LEFT]:   player.x = player.x - player_speed
if keys[pygame.K_RIGHT]:  player.x = player.x + player_speed
if player.left < 0:       player.left = 0
if player.right > WIDTH:  player.right = WIDTH
```
