# Session 8: Score, Lives, Game Over 🏆

**Time:** 2 h · **Answer file:** `code/s08_space_defender_v1.py` · **Catch-up starter:** `code/s08_space_defender_v1_starter.py`
**New ideas (3):** drawing text · lives and a `game_over` flag · restarting

## 🎯 Mission
Finish **Space Defender v1**: a score on screen, three lives, a GAME OVER screen, and R to try again. The first complete game!

## 🧰 Before class
- Paper "game state" signs: **PLAYING** and **GAME OVER**.
- Tokens or sticky hearts for lives. A scoreboard sheet.

## ⏱️ Plan

| Min | Block |
|---|---|
| 0-10 | Warm-up: shoot enemies. "Where is the score right now?" (In the Shell.) |
| 10-25 | **Unplugged: board game scoring & the stage manager** |
| 25-45 | Build 1: score and lives on screen |
| 45-55 | Break |
| 55-85 | Build 2: enemies hurt you, game over, restart |
| 85-105 | Make it yours: balance your game |
| 105-115 | Break it on purpose / playtest swap |
| 115-120 | Show me + **celebrate** |

## 🧠 Unplugged
**Board game scoring (10 min).** Play a quick card game: each child has 3 heart tokens. A teacher "enemy" throws a soft ball; if it hits you, hand in a heart. At 0 hearts you sit down. That is `lives` and `game_over`.

**The stage manager (5 min).** One child holds up the sign **PLAYING** or **GAME OVER**. The other actors only *move* when the sign says PLAYING. Switch the sign: everyone freezes. That is our `game_over` flag, the simplest **game state**. A flag is just a variable that is `True` or `False`.

## 🛠️ Guided build

Save As `space_defender_v1.py` from Session 7.

### Step 1: a font and text
Above the loop:
```python
WHITE = (255, 255, 255)
font = pygame.font.SysFont("Arial", 30)
big_font = pygame.font.SysFont("Arial", 70)
lives = 3
game_over = False
```
In DRAW:
```python
    score_text = font.render("Score: " + str(score), True, WHITE)
    screen.blit(score_text, (10, 10))
    lives_text = font.render("Lives: " + str(lives), True, WHITE)
    screen.blit(lives_text, (WIDTH - 140, 10))
```
Two steps: `render` turns words into a picture; `blit` pastes the picture on screen. `str(score)` turns a number into text so `+` can glue it to the words. (Remember the cards demo from Session 2!)

### Step 2: enemies hurt you (UPDATE)
```python
    for enemy in enemies[:]:
        if enemy.colliderect(player):
            enemies.remove(enemy)
            lives = lives - 1
            if lives <= 0:
                game_over = True
```
Delete the `print("Score:"...)` line from Session 7 if you like.

### Step 3: freeze the game when it's over
Indent **all the UPDATE code** (movement, lasers, spawning, hits) under:
```python
    if game_over == False:
        ...
```
Tip in Thonny: select all those lines, press **Tab**. This is the stage manager: when the sign says GAME OVER nobody moves.

### Step 4: the GAME OVER screen
In DRAW, wrap the game drawing in `if game_over == False:` and add:
```python
    else:
        over_text = big_font.render("GAME OVER", True, RED)
        screen.blit(over_text, (WIDTH // 2 - over_text.get_width() // 2, 200))
        again_text = font.render("Press R to play again", True, YELLOW)
        screen.blit(again_text, (WIDTH // 2 - again_text.get_width() // 2, 360))
```
`WIDTH // 2 - text.get_width() // 2` **centres** the text.

### Step 5: restart (CHECK phase, with the other keys)
```python
            if event.key == pygame.K_r and game_over == True:
                score = 0
                lives = 3
                lasers = []
                enemies = []
                game_over = False
```
Putting every variable back = starting fresh. Also make SPACE only shoot when `game_over == False`. Compare with `code/s08_space_defender_v1.py`.

## 🌟 Make it yours
- ⭐ Change the number of lives, the speed, the colours, the title.
- ⭐⭐ Show the **final score** on the Game Over screen. Give the player 5 lives.
- ⭐⭐⭐ Add a `high_score` that only updates when `score > high_score`, and show it. Add a "LEVEL" that makes enemies faster every 10 points.

## 💥 Break it on purpose / playtest swap
- Forget `str(...)`: `TypeError: can only concatenate str (not "int")`. (The Session 2 trap again!)
- Forget to reset `enemies = []` on restart: enemies from the last round are still there.
- **Playtest swap (10 min):** play your neighbour's game. Write one thing you loved and one thing that's too hard/easy on a sticky note. Fix one thing.

## ✅ Show me
- [ ] A game with score, lives, game over, and restart that works twice in a row.
- [ ] Can say what a "flag" is and where `game_over` is used.
- [ ] Hit one **bug** and fix it using the red text.

## 🧑‍🏫 Teacher notes
- **Make a thing of this moment.** It is the first finished game. Applause, photos, demo three on the projector.
- **If someone falls behind:** catch-up starter: `lives - 1`, `0`, `True`. If indenting the whole UPDATE block is too much, give them the finished file and have them find every place `game_over` appears.
- **Stretch (for anyone ahead):** convert the restart into a function without `global`, or ask: "what else could be a state?" (title screen, pause).
- **Common stumbles:** the big indent block going wrong; `else` aligned with the wrong `if`; restart not resetting `spawn_timer`.
- *The original course used `global` here. We don't. The inline reset is visible and needs no new concept.*

## 📇 Cheat card
```
font = pygame.font.SysFont("Arial", 30)
text = font.render("Score: " + str(score), True, WHITE)
screen.blit(text, (x, y))
game_over = False  ...  if game_over == False:  ...
centre text:  WIDTH // 2 - text.get_width() // 2
```
