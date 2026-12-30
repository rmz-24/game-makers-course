# Session 13: Coins, Camera & Showcase 🪙

**Time:** 2 h · **Answer file:** `code/s13_coin_quest.py` · **Catch-up starter:** `code/s13_coin_quest_starter.py`
**New ideas (3):** collecting things · the camera (we move the *world*) · a win state

## 🎯 Mission
Add coins, a level wider than the screen with a camera that follows the hero, and a YOU WIN screen. Then hold an **arcade day**.

## 🧰 Before class
- A long strip of paper (3 sheets taped end to end) and a cardboard "window" frame the size of **one** sheet.
- Stickers or tokens for "coins".
- Prepare the arcade: a couple of machines for free play, a sign-up sheet, and a feedback card per child.
- ✅ Test that `s13_coin_quest.py` is completable.

## ⏱️ Plan

| Min | Block |
|---|---|
| 0-10 | Warm-up: play last week's levels. "What was the hardest jump?" |
| 10-25 | **Unplugged: the camera window** |
| 25-45 | Build 1: coins |
| 45-55 | Break |
| 55-85 | Build 2: the camera and win screen |
| 85-105 | Design the **final level** |
| 105-120 | **ARCADE DAY** |

## 🧠 Unplugged: the camera window (15 min)
Lay the long paper strip (the level, 3 screens wide) on the floor. Stick a few coin stickers on it. A child holds the cardboard frame over one end: *"This is the screen. It only shows what's in the frame."* Now to follow the hero: **slide the frame**... or, slide the *paper* the other way underneath a fixed frame. Same picture! In code, we do the second: **we never move a camera; we slide the whole world left** by `camera_x`. Every drawing subtracts it.

## 🛠️ Guided build

Save As `coin_quest.py` from Session 12.

### Step 1: coins in the map
A `c` in the map is a coin. In the loop that reads the map, add:
```python
all_coins = []                            # above the loop

        elif letter == "c":
            all_coins.append(pygame.Rect(x + 8, y + 8, 24, 24))
```
After the loop:
```python
TOTAL_COINS = len(all_coins)
coins = all_coins[:]          # a COPY: we collect from this one
coin_frames = [load("coin_%d.png" % i) for i in range(4)]
score = 0
```
Use the full 40-column map from `code/s13_coin_quest.py` (wider than the screen!).

### Step 2: collect (UPDATE)
```python
    for coin in coins[:]:
        if hero.colliderect(coin):
            coins.remove(coin)
            score = score + 1
```
The same `colliderect`, the same remove-from-a-copy pattern you've used since Session 6. Draw `coin_frames[anim_frame % 4]` at each coin.

### Step 3: the camera
```python
LEVEL_WIDTH = len(LEVEL[0]) * TILE

    camera_x = hero.centerx - WIDTH // 2     # keep the hero centred
    if camera_x < 0:
        camera_x = 0                         # not past the left edge
    if camera_x > LEVEL_WIDTH - WIDTH:
        camera_x = LEVEL_WIDTH - WIDTH       # not past the right edge
```
And **every draw subtracts `camera_x`**:
```python
    screen.blit(img, (x - camera_x, y))
    screen.blit(pic, (hero.x - camera_x, hero.y))
    screen.blit(coin_pic, (coin.x - camera_x, coin.y))
```
Make the right-hand wall use `LEVEL_WIDTH`, not `WIDTH`: `if hero.right > LEVEL_WIDTH: hero.right = LEVEL_WIDTH`.

Bonus: skip tiles you can't see: `if -TILE <= x - camera_x <= WIDTH:`. And clouds that move at `-camera_x * 0.3` give the same parallax you used on the stars.

### Step 4: win!
```python
        if len(coins) == 0:
            won = True
```
Add `won = False`. Freeze movement when `won` is `True`, draw a "YOU WIN!" panel, and let **R** reset: hero back to the start, `coins = all_coins[:]`, `score = 0`, `won = False`.

Compare with `code/s13_coin_quest.py`.

## 🌟 Make it yours (final level, 20 min)
- ⭐ Move coins and platforms around in the map. Place 5 more coins.
- ⭐⭐ Build a brand-new 40-column level with a pit and 8+ coins. Playtest it from start to YOU WIN.
- ⭐⭐⭐ Add moving platforms, an enemy that patrols (`enemy.x += speed`, reverse at walls), or a timer. Or: hide a secret coin.

**Design rule for beatable levels:** *at most 3 tiles up and 3 tiles across between platforms, but only 2 across when it is 3 up.* Always test your own level to the end.

## 💥 Break it on purpose
- Remove the `camera_x` clamps: the camera runs off the edge of the world and shows a blank sky.
- Forget to subtract `camera_x` from just the hero: the hero walks off-screen while the world stays put.
- Change `0.3` to `1.0`: the clouds stick to the ground (no depth).

## 🎪 Arcade day (15 min)
- Each child's level is saved as `my_level.py` on a shared machine (or they walk around the room).
- Everyone plays at least **three** other levels and fills in a feedback card: *one thing I loved · one thing that surprised me*.
- Pick the "Most Creative", "Hardest but Fair" and "Best Art" levels. **No losers:** every finished game gets played and applauded.
- Take a class photo with the final screens.

## ✅ Show me
- [ ] Their game can be played from start to the YOU WIN screen.
- [ ] Can explain the camera trick: "The camera doesn't move; the world slides the other way."
- [ ] Can name one idea they'd add next, and where in the code it would go.

## 🧑‍🏫 Teacher notes
- **If someone falls behind:** catch-up starter blanks: half the width, `-`, `0`. Their win: a level made by *them* that other people enjoyed.
- **Stretch (for anyone ahead):** ask for a **level editor**: a second mode that lets you click a tile to change it and writes out the map; or save/load levels as `.txt` files.
- **Common stumbles:** subtracting `camera_x` in some places but not others, `LEVEL_WIDTH` miscalculated, win check inside the wrong block (all coins gone but nothing happens).
- **Closing the course:** give each child a one-page certificate listing the two games they built. Send the code folder home. Encourage repainting art as home practice.

## 🚀 What next?
- **Space Defender:** power-ups, enemy types worth different points, a high score saved to a file, a title screen.
- **Coin Quest:** enemies, moving platforms, a timer, multiple levels, a double jump, music.
- **Bonus file:** `s13_coin_quest_levels.py` has a level menu, 6 levels, springs (`S`), spikes (`^`) and two bosses, King Coin and Moh. Play it, then read how a boss works and change him (faster? more hearts? a different attack?).
- **Both:** a menu, better art, your own idea for game #3.

## 📇 Cheat card
```
coins = all_coins[:]                  copy, so you can reset
camera_x = hero.centerx - WIDTH // 2  centre the hero, then clamp 0..LEVEL_WIDTH - WIDTH
screen.blit(img, (x - camera_x, y))   EVERY draw subtracts camera_x
len(coins) == 0                       all collected -> won = True
```
