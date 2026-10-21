# 🎮 PyGame Formation v2 — Two Games in 20 Hours

10 sessions × 2h. Every file here runs.

```
make_assets.py      run this ONCE -> creates assets/
assets/             28 PNGs (already generated for you)
session_01..05.py   Space Defender  (shapes)
session_06..07.py   Space Defender  (real art + animation)
session_08..10.py   Coin Quest      (platformer)
PyGame_Course_COMPLETE.md   the full kid-friendly guide (all 10 sessions, every code block inline)
PyGame_Course_v2.md         shorter instructor summary
```

## Setup

```bash
pip install pygame
python make_assets.py      # only needed once (assets/ is already included)
python session_10.py       # try the finished platformer
```

## The three blocks

| Sessions | What | End result |
|---|---|---|
| **1–5** | Python + first game | Space Defender, built from rectangles |
| **6–7** | Real art | The same game with images, animation, parallax |
| **8–10** | Second game | Coin Quest: gravity, platforms, camera |

## What each file does

| File | Session | Run it and you get | Controls |
|---|---|---|---|
| `session_01.py` | Python Basics | Guess the Number in the console | — |
| `session_02.py` | Window & Ship | Ship drawn on screen | — |
| `session_03.py` | Move & Shoot | Ship flies and fires lasers | ← → , SPACE |
| `session_04.py` | Enemies & Score | Shoot enemies, score climbs | ← → , SPACE |
| `session_05.py` | Lives & Game Over | **Space Defender, complete** | ← → , SPACE, R |
| `session_06.py` | Real Art | Same game — now with art + parallax stars | ← → , SPACE, R |
| `session_07.py` | Animation | Flickering engine, wobbling aliens, explosions | ← → , SPACE, R |
| `session_08.py` | Gravity | A hero who jumps on a flat field | ← → , SPACE |
| `session_09.py` | Platforms | A real level built from a text map | ← → , SPACE |
| `session_10.py` | Coins & Camera | **Coin Quest, complete** — 8 coins, scrolling level | ← → , SPACE, R |

## The art

`make_assets.py` draws all 28 PNGs using PyGame itself. Nothing to download, nothing to license, works offline.

**Best homework in the course:** open any PNG in a paint program, repaint it, save. The code loads it unchanged. Kids get to make the game *theirs*.

## Editing the levels

Sessions 9 and 10 build the level from letters:

```python
LEVEL = [
    "..........GGG.......",
    "GGGGGGGGGGGGGGGGGGGG",
]
```
`G` = grass, `D` = dirt, `c` = coin, `.` = air. Change a dot to a `G` and a platform appears. No level editor needed — this is how real games do it.

## Things worth breaking on purpose

Each is a ready 5-minute lesson:

- `session_06.py` — delete `.convert_alpha()` → transparency turns into ugly black boxes
- `session_06.py` — make both star layers the same speed → depth disappears
- `session_07.py` — set `ANIM_SPEED = 1`, then `30` → find what feels right
- `session_08.py` — `GRAVITY = 0.2` (moon) then `3` (anvil); remove `and on_ground` → infinite mid-air jumping
- `session_09.py` — merge the two collision passes into one → the hero sticks to walls. **This is why the golden rule exists.**
- `session_10.py` — delete the `camera_x` clamps → the camera runs off the edge of the world

## For instructors

- Sessions 1–5 move at **double** the old pace (two old sessions each). Use the files as checkpoints for anyone falling behind.
- Session 8 (gravity in two lines) gets the biggest reaction. Give it room.
- Session 9 (per-axis collision) is the hardest. If something overruns, let it be this one.
- These files are the **answer key**, not a handout. Students should type it — the typos are the curriculum.
