# 🎮 Game Makers: Build Two Games with Python & PyGame

**Ages 10-16 · no experience needed · 13 sessions × 2 hours = 26 hours · two finished games**

This is the reworked version of the original "PyGame Formation v2". It keeps what worked (two real games, self-made art, level maps, break-it-on-purpose) and fixes what didn't (a Session 1 with nine concepts, a doubled pace, nothing offline, no help with errors, no way to check understanding).

## What kids build

| Game | Sessions | What it is |
|---|---|---|
| 🚀 **Space Defender** | 3-10 | A space shooter: move, shoot, score, lives, art, animation, explosions, sound |
| 🪙 **Coin Quest** | 11-13 | A platformer: gravity, jumping, a level made of letters, a scrolling camera, 12 coins to collect |

## Folder map

```
README.md              you are here
TEACHER_GUIDE.md       how to run the course: pacing, assessment, answers
TROUBLESHOOTING.md     read-an-error guide + the 15 most common mistakes (hand this to kids!)
GLOSSARY.md            every word in one sentence
sessions/              one file per session (S00 setup, S01 ... S13)
code/                  the answer files (checkpoints), the fill-in-the-blank catch-up starters,
                       make_assets.py and the assets/ folder (art + 2 sounds)
```

## Quick start (teacher)

```bash
pip install pygame-ce       # recommended (required on Python 3.14+)
cd code
python s13_coin_quest.py    # try the finished platformer
python s10_space_defender_final.py
python s13_coin_quest_levels.py   # bonus: level menu, 6 levels and two bosses
```

Use `pygame-ce`, not plain `pygame`: plain `pygame` 2.6.1 has no ready-made build for Python 3.14, so pip compiles it without fonts or PNG support and the games crash on `pygame.font`. `pygame-ce` is a drop-in replacement: same `import pygame`, same code. If plain `pygame` is already installed, run `pip uninstall pygame` first.

Run from inside `code/`: the games look for the `assets/` folder next to them. (Thonny does this automatically.)
`python make_assets.py` rebuilds all the art and sounds if anything is missing.

## One course for everyone

Every student, whatever their age, follows the same 13 sessions from `sessions/S00_Setup.md`. The difference between a 10-year-old and a 16-year-old is handled *inside* each session, not by splitting the class:

- **Everyone types in small steps** (3-5 lines, then run) and predicts before running.
- **Tiered challenges** (⭐ / ⭐⭐ / ⭐⭐⭐) in "Make it yours": each student goes as far as they can.
- **Catch-up starters** (fill-in-the-blank files, Sessions 5-13) for anyone who falls behind or misses a session.
- **Stretch ideas** in each session's teacher notes for anyone who finishes early.

Everyone ends at the same two games and trades them on arcade day.

## The schedule

| # | Session | New ideas (max 3) | Ends with | File |
|---|---|---|---|---|
| 0 | Setup (30 min) | install, run | A window that opens | `S00_Setup.md` |
| 1 | Talk to the Computer | `print`, strings, variables | My Info Card | `S01_Talk_to_the_Computer.md` |
| 2 | Build a Real Game | `int()`, `random`, `while` (after Session 1 covered variables, loops, conditions, `input`) | Guess the Number | `S02_Build_a_Real_Game.md` |
| 3 | Your First Window | game loop, colours, mouse | A window that follows you | `S03_Your_First_Window.md` |
| 4 | Where Is Everything? | coordinates, `Rect`, shapes | A ship on screen | `S04_Where_Is_Everything.md` |
| 5 | Move the Ship | held keys, boundaries | A ship that flies | `S05_Move_the_Ship.md` |
| 6 | Pew Pew! | lists, `KEYDOWN`, clean-up | A ship that shoots | `S06_Pew_Pew.md` |
| 7 | Enemies & Collisions | random spawn, timer, `colliderect` | Enemies that fall and die | `S07_Enemies_and_Collisions.md` |
| 8 | Score, Lives, Game Over | text, lives, game state, restart | **Space Defender v1** | `S08_Score_Lives_Game_Over.md` |
| 9 | Pictures & Animation | `image.load`, `blit`, flip-books | The game with real art | `S09_Pictures_and_Animation.md` |
| 10 | Juice It Up | parallax, explosions, sound | **Space Defender, final** | `S10_Juice_It_Up.md` |
| 11 | Gravity & Jumping | velocity, gravity, jump | A hero who jumps | `S11_Gravity_and_Jumping.md` |
| 12 | Platforms & the Golden Rule | letter-maps, one-axis collision, flip | A level you designed | `S12_Platforms.md` |
| 13 | Coins, Camera & Showcase | collectables, camera, win | **Coin Quest** + arcade day | `S13_Coins_Camera_Showcase.md` |

Total: Python 6 h · Space Defender with shapes 12 h · with art 4 h · Coin Quest 6 h = **28 h**.
Need to fit 20 hours? See "The 20-hour version" in `TEACHER_GUIDE.md`.

## Every session has the same shape

| Min | Block |
|---|---|
| 0-10 | Warm-up: run last session's file, explain one line |
| 10-25 | **Unplugged hook** (away from the computer) |
| 25-45 | Guided build, part 1 (teacher codes one idea, everybody types it) |
| 45-55 | Break (no screens) |
| 55-85 | Guided build, part 2 |
| 85-105 | **Make it yours** (⭐ / ⭐⭐ / ⭐⭐⭐ challenges) |
| 105-115 | **Break it on purpose** |
| 115-120 | Show me |

## What changed from v2, and why

| Original | Now | Why |
|---|---|---|
| Session 1 = 9 concepts | Sessions 1-2, three ideas each (Session 1 covers the basics, Session 2 builds a real game) | Beginners need time per idea |
| Sessions 1-5 at double pace | Python + Space Defender over Sessions 1-10 | Pace matches the learner |
| One pace for "10-16" | One course, with tiered challenges, catch-up starters and stretch ideas | A 10-year-old and a 16-year-old move at different speeds, but can share one class |
| Nothing away from the screen | Hook in every session | Physical → picture → code |
| No error help | `TROUBLESHOOTING.md`, taught in Session 1 | Red text is the #1 reason kids quit |
| Lists of `[x, y]` and `laser[1]` | `pygame.Rect` objects (`laser.y`) | Readable, and needed later anyway |
| `global` + `reset_game()` | Reset the variables inline | One less scary idea |
| Two list tricks (`[:]` and comprehensions) | Only the `[:]` copy, used everywhere | One pattern to learn |
| Gravity 0.8 + "coyote time" patch | Whole-number physics (gravity 1, jump -16) | The flicker bug disappears at the root; no patch needed |
| Coin Quest map | New map, checked by search | The old map had 4 of 8 coins that cannot be reached (see below) |
| No checks | A 60-second "Show me" every session | Teacher and kid both know it landed |

**A bug worth knowing about.** In the original Coin Quest, a jump reaches about 3.4 tiles high, but some of its platforms sat higher than any chain of jumps could reach, so 4 of the 8 coins were impossible to collect (an exhaustive search of every jump sequence confirms it, with the original's own gravity and jump values) and the "YOU WIN" screen could never appear. The new level in `s13_coin_quest.py` was verified by exhaustively simulating every jump sequence: all 12 coins are reachable. The same check was run on the 4 extra levels in the bonus `s13_coin_quest_levels.py` (springs and spikes included): all 62 of their coins are reachable too. If kids design their own levels, rule of thumb: **at most 3 tiles up, at most 3 tiles across, and only 2 across when it is 3 up.**

## Credits & licence

All art and sounds are drawn/synthesised by `make_assets.py` with PyGame itself. Nothing to download, nothing to license. Kids are encouraged to repaint the PNGs; the code loads them unchanged.
