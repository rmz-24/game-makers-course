# Session 12: Platforms & the Golden Rule 🧱

**Time:** 2 h · **Answer file:** `code/s12_platforms.py` · **Catch-up starter:** `code/s12_platforms_starter.py`
**New ideas (3):** a level drawn with letters · collide **one direction at a time** · flipping a picture + a run cycle

*This is the hardest session. It is also the one where the hero finally walks around in a world you designed.*

## 🎯 Mission
Build a level from a map of letters, land on platforms, bump your head on blocks, and watch the hero run, turn and jump with the right picture.

## 🧰 Before class
- Masking tape: tape the level map (see Step 1) on the floor, **one square = 1 tile ≈ 50 cm**.
- A "wall corner": two tables forming an L. Chairs as blocks.
- Graph paper for level design.

## ⏱️ Plan

| Min | Block |
|---|---|
| 0-10 | Warm-up: jump-feel demo; each child shows their gravity numbers. |
| 10-25 | **Unplugged: walk the map & the corner experiment** |
| 25-45 | Build 1: the level and the tiles |
| 45-55 | Break |
| 55-85 | Build 2: collision, one axis at a time |
| 85-105 | Make it yours: design your level |
| 105-115 | Break it on purpose: merge the two passes |
| 115-120 | Show me |

## 🧠 Unplugged

**Walk the map (5 min).** Read the letters of a level out loud while a child walks it on the taped floor: `.` = air (step through), `G` = block (can't walk through). The letters are the level.

**The Corner Experiment (10 min). Why we do one direction at a time.**
1. Tape a wall and a floor meeting at an inside corner. A child walks *diagonally* into the corner. "You're stuck. Which way should you be pushed back: *along the floor*, or *along the wall*? You can't tell! Both were blocked at once."
2. Now do it again in two moves: **first** walk sideways only. If a wall blocks you, stop. **Then** step forward only; if the floor blocks you, stop. Now it is always obvious which way to push back. 
3. That's the **Golden Rule of collision: move on one axis, fix it. Then the other axis, fix it.** Skip it, and heroes stick to walls, shake, or fall through corners.

## 🛠️ Guided build

Save As `platforms.py` from Session 11.

### Step 1: the level is text
```python
TILE = 40
LEVEL = [
    "....................",
    "....................",
    ...
    "...............GGGG.",
    ".GGG................",
    "..........GGGG......",
    "....................",
    ".....GGG............",
    "....................",
    "GGGGGGGGGGGGGGGGGGGG",
    "DDDDDDDDDDDDDDDDDDDD",
]
```
(Copy the whole map from `code/s12_platforms.py`.) `G` = grass block, `D` = dirt, `.` = air. Each letter is a 40 × 40 pixel tile. Change a dot to a `G`, run, and a platform appears.

### Step 2: letters → rectangles (once!)
```python
solids = []
tiles_to_draw = []
for row_number, row in enumerate(LEVEL):
    for col_number, letter in enumerate(row):
        x = col_number * TILE
        y = row_number * TILE
        if letter == "G" or letter == "D":
            solids.append(pygame.Rect(x, y, TILE, TILE))
            ...
```
`enumerate` gives us the **number** and the **item** together (row 0, row 1, ...). `col_number * TILE` turns "column 3" into "pixel 120". We do this **once at the start**, not 60 times a second. DRAW: `for img, x, y in tiles_to_draw: screen.blit(img, (x, y))`.

### Step 3: THE GOLDEN RULE
```python
    # 1) sideways
    hero.x = hero.x + move_x
    for block in solids:
        if hero.colliderect(block):
            if move_x > 0:
                hero.right = block.left
            elif move_x < 0:
                hero.left = block.right

    # 2) up and down
    hero_vy = hero_vy + GRAVITY
    hero.y = hero.y + hero_vy
    on_ground = False
    for block in solids:
        if hero.colliderect(block):
            if hero_vy > 0:
                hero.bottom = block.top
                on_ground = True
            elif hero_vy < 0:
                hero.top = block.bottom
            hero_vy = 0
```
Read it aloud in plain words: *"Move sideways. If I'm inside a block, push myself out the way I came. Then fall. If I'm inside a block, push myself out: on top if I was falling, below if I was jumping."*
(Add `MAX_FALL = 20` and cap `hero_vy` so the hero can't fall faster than a block is thick.)

### Step 4: flip and run
```python
    if on_ground == False:
        pic = hero_frames[5]                       # jumping
    elif move_x != 0:
        pic = hero_frames[1 + anim_frame % 4]      # running: 1, 2, 3, 4
    else:
        pic = hero_frames[0]                       # standing
    if facing_right == False:
        pic = pygame.transform.flip(pic, True, False)
```
**One drawing, both directions.** `flip(pic, True, False)` mirrors left↔right. Compare with `code/s12_platforms.py`.

## 🌟 Make it yours
- ⭐ Change the map: add platforms, holes, a staircase.
- ⭐⭐ Design a **new level**. Rule: *platforms at most 3 tiles higher and at most 3 tiles away from the last one (2 tiles away if 3 higher)*, or nobody can reach them. Test it yourself!
- ⭐⭐⭐ **Coyote time:** let the player jump for a few frames after walking off a ledge (`ground_timer`). Or add a ladder tile or spikes (`^`).

## 💥 Break it on purpose
**Merge the two passes.** Move the hero `x` and `y` first, then run *one* collision loop that checks both. Run into a wall while jumping. Stuck! Shaky! The hero jitters at corners. *This* is why the golden rule exists. (Undo it.)

| Other breaks | What you see |
|---|---|
| Delete the `hero_vy = 0` in the up/down pass | Bonk your head and the hero *hangs* under the block instead of dropping at once |
| Set `MAX_FALL = 200` (stretch) | Harmless here, but in a very tall level the hero would eventually move farther per frame than a block is thick and **tunnel** through the floor. That's why games cap falling speed. |
| Make the level 21 characters wide on one row | Misaligned platform (check every row is the same length) |

## ✅ Show me
- [ ] Hero runs, turns, jumps, lands and bonks on their own custom level.
- [ ] Can explain the Golden Rule in one sentence ("One direction at a time").
- [ ] Changed a letter in the map and predicted what would appear.

## 🧑‍🏫 Teacher notes
- **Expect this to overrun.** That's fine: the Golden Rule matters more than finishing the run cycle. If time is short, give the finished `solids` / `tiles_to_draw` code as a copy-paste block and spend the time on collision.
- **If someone falls behind:** catch-up starter `s12_platforms_starter.py` (blanks: `block.left`, `True`, `block.top`/`True`). The goal: they **design and test a level** and understand "a letter becomes a block".
- **Stretch (for anyone ahead):** implement moving platforms, or a one-way platform (land from above, pass through from below); or discuss why checking *all* blocks each frame is slow and how a spatial grid would help.
- **Common stumbles:** map rows of different lengths, confusing `row` and `col` order (`LEVEL[row][col]`), `hero.bottom = block.top` in the wrong pass.
- **Level-design safety check:** if a kid designs an unreachable platform, that's learning, not failure. Let them discover it by playing.

## 📇 Cheat card
```
LEVEL = ["....", "GGGG"]       letters -> tiles (once, at the start)
1) hero.x += move  -> push out sideways
2) hero.y += vy    -> push out up/down  (landing = on_ground = True)
One direction at a time. ALWAYS.
pygame.transform.flip(pic, True, False)    mirror left-right
```
