# 🎮 Game Makers: Build Two Games with Python & PyGame

**Ages 10-16 · no experience needed · 14 sessions × 2 hours = 28 hours · two finished games**

This is the reworked version of the original "PyGame Formation v2". It keeps what worked (two real games, self-made art, level maps, break-it-on-purpose) and fixes what didn't (a Session 1 with nine concepts, a doubled pace, nothing offline, no help with errors, no way to check understanding). The reasoning is in `../ramzi_report.md`.

## What kids build

| Game | Sessions | What it is |
|---|---|---|
| 🚀 **Space Defender** | 4-11 | A space shooter: move, shoot, score, lives, art, animation, explosions, sound |
| 🪙 **Coin Quest** | 12-14 | A platformer: gravity, jumping, a level made of letters, a scrolling camera, 12 coins to collect |

## Folder map

```
README.md              you are here
TEACHER_GUIDE.md       how to run the course: pacing, assessment, answers
TROUBLESHOOTING.md     read-an-error guide + the 15 most common mistakes (hand this to kids!)
GLOSSARY.md            every word in one sentence
sessions/              one file per session (S00 setup, S01 ... S14)
code/                  the answer files (checkpoints), the fill-in-the-blank catch-up starters,
                       make_assets.py and the assets/ folder (art + 2 sounds)
```

## Quick start (teacher)

```bash
pip install pygame          # if PNGs fail to load, use:  pip install pygame-ce
cd code
python s14_coin_quest.py    # try the finished platformer
python s11_space_defender_final.py
```

Run from inside `code/`: the games look for the `assets/` folder next to them. (Thonny does this automatically.)
`python make_assets.py` rebuilds all the art and sounds if anything is missing.

## One course for everyone

Every student, whatever their age, follows the same 14 sessions from `sessions/S00_Setup.md`. The difference between a 10-year-old and a 16-year-old is handled *inside* each session, not by splitting the class:

- **Everyone types in small steps** (3-5 lines, then run) and predicts before running.
- **Tiered challenges** (⭐ / ⭐⭐ / ⭐⭐⭐) in "Make it yours": each student goes as far as they can.
- **Catch-up starters** (fill-in-the-blank files, Sessions 6-14) for anyone who falls behind or misses a session.
- **Stretch ideas** in each session's teacher notes for anyone who finishes early.

Everyone ends at the same two games and trades them on arcade day.

## The schedule

| # | Session | New ideas (max 3) | Ends with | File |
|---|---|---|---|---|
| 0 | Setup (30 min) | install, run | A window that opens | `S00_Setup.md` |
| 1 | Talk to the Computer | `print`, strings, variables | My Info Card | `S01_Talk_to_the_Computer.md` |
| 2 | Ask & Decide | `input`, `int()`, `if/elif/else` | Rocket Quiz | `S02_Ask_and_Decide.md` |
| 3 | Repeat & Create | `for`, `while`, `random` | Guess the Number | `S03_Repeat_and_Create.md` |
| 4 | Your First Window | game loop, colours, mouse | A window that follows you | `S04_Your_First_Window.md` |
| 5 | Where Is Everything? | coordinates, `Rect`, shapes | A ship on screen | `S05_Where_Is_Everything.md` |
| 6 | Move the Ship | held keys, boundaries | A ship that flies | `S06_Move_the_Ship.md` |
| 7 | Pew Pew! | lists, `KEYDOWN`, clean-up | A ship that shoots | `S07_Pew_Pew.md` |
| 8 | Enemies & Collisions | random spawn, timer, `colliderect` | Enemies that fall and die | `S08_Enemies_and_Collisions.md` |
| 9 | Score, Lives, Game Over | text, lives, game state, restart | **Space Defender v1** | `S09_Score_Lives_Game_Over.md` |
| 10 | Pictures & Animation | `image.load`, `blit`, flip-books | The game with real art | `S10_Pictures_and_Animation.md` |
| 11 | Juice It Up | parallax, explosions, sound | **Space Defender, final** | `S11_Juice_It_Up.md` |
| 12 | Gravity & Jumping | velocity, gravity, jump | A hero who jumps | `S12_Gravity_and_Jumping.md` |
| 13 | Platforms & the Golden Rule | letter-maps, one-axis collision, flip | A level you designed | `S13_Platforms.md` |
| 14 | Coins, Camera & Showcase | collectables, camera, win | **Coin Quest** + arcade day | `S14_Coins_Camera_Showcase.md` |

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
| Session 1 = 9 concepts | Sessions 1-3, three ideas each | Beginners need time per idea |
| Sessions 1-5 at double pace | Python + Space Defender over Sessions 1-11 | Pace matches the learner |
| One pace for "10-16" | One course, with tiered challenges, catch-up starters and stretch ideas | A 10-year-old and a 16-year-old move at different speeds, but can share one class |
| Nothing away from the screen | Hook in every session | Physical → picture → code |
| No error help | `TROUBLESHOOTING.md`, taught in Session 1 | Red text is the #1 reason kids quit |
| Lists of `[x, y]` and `laser[1]` | `pygame.Rect` objects (`laser.y`) | Readable, and needed later anyway |
| `global` + `reset_game()` | Reset the variables inline | One less scary idea |
| Two list tricks (`[:]` and comprehensions) | Only the `[:]` copy, used everywhere | One pattern to learn |
| Gravity 0.8 + "coyote time" patch | Whole-number physics (gravity 1, jump -16) | The flicker bug disappears at the root; no patch needed |
| Coin Quest map | New map, checked by search | The old map had 4 of 8 coins that cannot be reached (see below) |
| No checks | A 60-second "Show me" every session | Teacher and kid both know it landed |

**A bug worth knowing about.** In the original Coin Quest, a jump reaches about 3.4 tiles high, but some of its platforms sat higher than any chain of jumps could reach, so 4 of the 8 coins were impossible to collect (an exhaustive search of every jump sequence confirms it, with the original's own gravity and jump values) and the "YOU WIN" screen could never appear. The new level in `s14_coin_quest.py` was verified by exhaustively simulating every jump sequence: all 12 coins are reachable. If kids design their own levels, rule of thumb: **at most 3 tiles up, at most 3 tiles across.**

## Credits & licence

All art and sounds are drawn/synthesised by `make_assets.py` with PyGame itself. Nothing to download, nothing to license. Kids are encouraged to repaint the PNGs; the code loads them unchanged.
