# Session 10: Pictures & Animation 🎨

**Time:** 2 h · **Answer file:** `code/s10_pictures_and_animation.py` · **Catch-up starter:** `code/s10_pictures_and_animation_starter.py`
**New ideas (3):** loading and drawing pictures (`image.load`, `blit`) · writing your own function (`load`) · animation = a list of pictures + a timer

## 🎯 Mission
Replace the grey boxes with real art, and make the ship's engine flicker and the aliens wobble.

## 🧰 Before class
- Sticky-note pads (5+ per child), pencils.
- `assets/` folder present next to the code (run `python make_assets.py` if not). Look at the PNGs in a file browser first: **the kids will want to repaint them**.

## ⏱️ Plan

| Min | Block |
|---|---|
| 0-10 | Warm-up: play last week's game. Playtest feedback round. |
| 10-25 | **Unplugged: flip-books** |
| 25-45 | Build 1: the `load` function and pictures |
| 45-55 | Break |
| 55-85 | Build 2: animation lists and the timer |
| 85-105 | Make it yours: repaint a PNG |
| 105-115 | Break it on purpose |
| 115-120 | Show me |

## 🧠 Unplugged: flip-books (15 min)
Each child draws a tiny stick figure on 5 sticky notes stacked on top of each other, a little different each time (arm up, arm down...). Flick the stack with a thumb. It moves! **An animation is just a list of pictures shown one after another.** Count the notes: that's `len(frames)`. Number them **0, 1, 2, 3, 4** (computers start counting at 0). Now flick slowly, then fast: that's the **animation speed**.

## 🛠️ Guided build

Save As `pictures.py` from Session 9. We swap the *drawing*, not the logic.

### Step 1: our own command
Our first **function**: a recipe we name once and reuse.
```python
import os            # at the top

def load(name):
    path = os.path.join("assets", name)
    return pygame.image.load(path).convert_alpha()
```
- `def` = "I'm defining a new command".
- It takes a file name and **gives back** (`return`) a ready picture.
- `os.path.join` builds `assets/ship_0.png` correctly on Windows, Mac and Linux.
- `convert_alpha()` keeps see-through parts see-through *and* makes drawing faster.

### Step 2: pictures instead of boxes
```python
ship_frames = [load("ship_0.png"), load("ship_1.png"), load("ship_2.png")]
laser_img = load("laser.png")
enemy_frames = [load("enemy_0.png"), load("enemy_1.png"),
                load("enemy_2.png"), load("enemy_3.png")]
```
The player's Rect now comes from the picture, so changing the art never breaks the game:
```python
player = ship_frames[0].get_rect(midbottom=(WIDTH // 2, HEIGHT - 10))
enemy_size = enemy_frames[0].get_width()
```

### Step 3: `blit` the pictures
Replace each `draw.rect(...)` with:
```python
screen.blit(ship_frames[0], player)        # the picture goes where the Rect is
screen.blit(laser_img, laser)
screen.blit(enemy_frames[0], enemy)
```
▶ Real art! (Delete the old `draw.polygon` ship nose.) Your lasers must be made with `laser_img.get_rect(midbottom=(player.centerx, player.top + 20))`.

### Step 4: the flip-book timer
Above the loop:
```python
anim_timer = 0
anim_frame = 0
ANIM_SPEED = 6
```
In UPDATE:
```python
    anim_timer = anim_timer + 1
    if anim_timer >= ANIM_SPEED:
        anim_timer = 0
        anim_frame = anim_frame + 1
```
In DRAW, pick the page:
```python
    ship_pic = ship_frames[anim_frame % len(ship_frames)]
    screen.blit(ship_pic, player)
```
`anim_frame` climbs forever: 0, 1, 2, 3, 4... `%` is the remainder after dividing, so with 3 frames it gives **0, 1, 2, 0, 1, 2...** and can never go past the end of the list. Do the same for the enemies. Compare with `code/s10_pictures_and_animation.py`.

## 🌟 Make it yours
- ⭐ Change `ANIM_SPEED` to 1, then 30, then find the speed that feels best.
- ⭐⭐ **Repaint a PNG** (open `assets/enemy_0.png` in Paint, GIMP or Piskel, change it, save). Run the game: your art, your game!
- ⭐⭐⭐ Add a 4th ship frame (draw `ship_3.png`!) or make the enemy animate faster than the ship using a second timer.

## 💥 Break it on purpose
| Break it | What happens | The lesson |
|---|---|---|
| Delete `.convert_alpha()` | Black boxes around pictures, and slower | Transparency + speed |
| Rename a file in the folder | `FileNotFoundError: ... assets/ship_0.png` | The name must match exactly. Read the path! |
| Use `anim_frame` without `% len(...)` | `IndexError: list index out of range` | `%` keeps us inside the list |

## ✅ Show me
- [ ] Space Defender with art, a flickering engine and wobbling aliens.
- [ ] Can explain in their own words: "what makes the engine flicker?" (a list of pictures and a timer).
- [ ] Can say what `load("ship_0.png")` does.

## 🧑‍🏫 Teacher notes
- **If someone falls behind:** catch-up starter `s10_pictures_and_animation_starter.py` has three blanks. Give the finished `load` function; no need to explain `os.path.join`. The repaint is the star activity: leave 25 minutes.
- **Stretch (for anyone ahead):** ask them to add a 2-frame hit-flash on the ship when it loses a life, or to load all frames with a list comprehension and discuss.
- **Common stumbles:** running the file from a different folder (`FileNotFoundError`: in Thonny, make sure the file is saved in `code/`), forgetting `get_rect`.
- **Big moment:** the first time the engine flickers. Let them sit with it.

## 📇 Cheat card
```
def load(name): ...        our own command, returns a picture
pic = load("ship_0.png")
screen.blit(pic, rect)     draw the picture at the Rect
frames[anim_frame % len(frames)]    next page of the flip-book
```
