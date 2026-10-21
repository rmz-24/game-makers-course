# Session 11: Juice It Up ✨

**Time:** 2 h · **Answer file:** `code/s11_space_defender_final.py` · **Catch-up starter:** `code/s11_space_defender_final_starter.py`
**New ideas (3):** parallax scrolling · explosions that delete themselves · sound effects

*"Juice" is what game designers call all the small effects that make a game feel great.*

## 🎯 Mission
Add a moving starfield with depth, explosions where enemies die, and sound. Finish **Space Defender** and show it off.

## 🧰 Before class
- Strips of coloured paper: one short strip (far), one long strip (near). Two small table-top "windows".
- A real clock face (or a drawing of one) for the `%` demo.
- Speakers or headphones. Check `assets/shoot.wav` and `assets/boom.wav` exist.

## ⏱️ Plan

| Min | Block |
|---|---|
| 0-10 | Warm-up: art game. Show-and-tell of repainted sprites. |
| 10-25 | **Unplugged: parallax strips & the clock** |
| 25-45 | Build 1: parallax stars |
| 45-55 | Break |
| 55-85 | Build 2: explosions and sound |
| 85-105 | Make it yours + final polish |
| 105-115 | Break it on purpose, then **mini-showcase** |
| 115-120 | Show me + take a screenshot of your game! |

## 🧠 Unplugged

**Parallax (10 min).** Look out of a window or a car: the trees nearby zoom past; the mountains far away barely move. Two kids slide paper strips behind a "window": a *near* strip (move it fast) and a *far* strip (move it slowly). Depth appears from nothing but **two different speeds**.

**The clock (5 min).** What time is it 3 hours after 11 o'clock? **2**, not 14. The clock **wraps around**. `%` does the same: `14 % 12 = 2`. That's how our picture counter and our scrolling background loop forever.

## 🛠️ Guided build

Save As `space_defender_final.py` from Session 10.

### Step 1: two star layers
```python
stars_far = load("stars_0.png")
stars_near = load("stars_1.png")
far_y = 0
near_y = 0
```
UPDATE (inside the `if game_over == False:` block):
```python
    far_y = (far_y + 1) % HEIGHT
    near_y = (near_y + 3) % HEIGHT
```
DRAW (right after `fill`, before the ship):
```python
    screen.blit(stars_far, (0, far_y))
    screen.blit(stars_far, (0, far_y - HEIGHT))
    screen.blit(stars_near, (0, near_y))
    screen.blit(stars_near, (0, near_y - HEIGHT))
```
**Why twice?** One copy slides down off the bottom; its twin, drawn exactly one screen-height above, slides in to fill the gap. `%` snaps back to 0, and nobody sees the jump.

### Step 2: explosions that clean themselves up
```python
boom_frames = [load("boom_%d.png" % i) for i in range(4)]
booms = []
```
When an enemy dies (inside the laser-hit code):
```python
    booms.append([enemy.x - 10, enemy.y - 10, 0])    # [x, y, which_picture]
```
Advance them every frame (UPDATE, outside the `if game_over` so they finish even at Game Over):
```python
    for boom in booms[:]:
        boom[2] = boom[2] + 0.25
        if boom[2] >= len(boom_frames):
            booms.remove(boom)
```
DRAW:
```python
    for boom in booms:
        screen.blit(boom_frames[int(boom[2])], (boom[0], boom[1]))
```
`+ 0.25` per frame means each picture lasts 4 frames. `int(2.75)` is `2` — it picks the picture. Same cleanup habit as lasers. Also call `booms.append(...)` when an enemy hits the ship, and `booms = []` in the restart code. (`"boom_%d.png" % i` fills in the number: `boom_0.png`, `boom_1.png`...)

### Step 3: sound
```python
try:
    pygame.mixer.init()
    shoot_sound = pygame.mixer.Sound(os.path.join("assets", "shoot.wav"))
    boom_sound = pygame.mixer.Sound(os.path.join("assets", "boom.wav"))
except pygame.error:
    shoot_sound = None
    boom_sound = None

def play(sound):
    if sound is not None:
        sound.play()
```
Call `play(shoot_sound)` when SPACE fires a laser, `play(boom_sound)` when something explodes. The `try / except` means a computer without speakers can still play the game. Compare with `code/s11_space_defender_final.py`.

## 🌟 Make it yours
- ⭐ Change star speeds. Make both the same: what happens to the depth?
- ⭐⭐ Slow-motion explosions (`0.05`) or fast ones (`0.5`). Record your own `shoot.wav` and put it in `assets/`.
- ⭐⭐⭐ Add a **title screen** (state `"title"` until SPACE is pressed), or a screen shake when you lose a life.

## 💥 Break it on purpose
- Set both parallax speeds to `1`. The depth is gone. *Two speeds make depth.*
- Delete the second `blit` of a star layer. A black gap scrolls through the sky.
- Remove `booms.remove(boom)`. The game slows over time and `IndexError` appears (`int(boom[2])` ≥ 4).

## ✅ Show me
- [ ] Final Space Defender with stars, explosions, sound.
- [ ] Can explain parallax in one sentence.
- [ ] A **sharing moment**: show the game to someone else and say one thing that was hard.
- [ ] Screenshot saved (`pygame.image.save(screen, "mygame.png")` — bonus!).

## 🧑‍🏫 Teacher notes
- **Run a 10-minute Space Defender showcase here**, with pairs playing each other's games. Build to Coin Quest as "game 2".
- **If someone falls behind:** catch-up starter blanks: parallax speeds, explosion speed. Keep the `try/except` explanation to one line ("if there's no sound card, don't crash").
- **Stretch (for anyone ahead):** have them write a function `spawn_boom(x, y)`; or let enemies drop power-ups.
- **Common stumbles:** `booms` being reset before the loop, forgetting `int()`, index out of range, missing `import os`.
- **If a machine has no sound:** it still works. Kids on shared headphones: take turns.

## 📇 Cheat card
```
y = (y + speed) % HEIGHT       scroll forever, then wrap
blit the layer twice: (0, y) and (0, y - HEIGHT)
booms.append([x, y, 0])        start an explosion
boom[2] = boom[2] + 0.25       advance;   int(boom[2]) = which picture
sound = pygame.mixer.Sound("file.wav");  sound.play()
```
