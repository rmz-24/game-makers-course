# 🎮 Build Your Own Games with Python & PyGame

### A complete course for young coders (ages 10–16)

**20 hours · 10 sessions · 2 hours each · TWO finished games**

---

## 👋 Welcome, future game maker!

By the end of this course you will have built **two complete video games**, all by yourself:

1. 🚀 **Space Defender** — a spaceship shooter. Blast the aliens, dodge them, rack up a score.
2. 🍄 **Coin Quest** — a jumping platformer. Run, leap between platforms, and collect every coin.

You'll start by making the computer say hello, and finish by making games your friends will actually want to play. Every step is small. Every session, something new appears on the screen. And by the end, you'll understand *how games really work* on the inside.

Let's go! 🎉

---

## 🧰 What you need before we start

- 💻 A computer (Windows, Mac, or Linux — any of them works)
- 🐍 **Python 3.10 or newer** — download free from [python.org](https://www.python.org)
- 📦 **PyGame** — the toolbox we use to make games
- ✏️ A code editor — we recommend **Thonny** (it's made for beginners) or **VS Code**

### Installing PyGame

Open a terminal (or the "Shell" at the bottom of Thonny) and type:

```bash
pip install pygame
```

Press Enter and wait a few seconds. To check it worked, type:

```python
import pygame
print(pygame.version.ver)
```

If you see a number like `2.6.1`, you're ready to fly! 🚀
If you see a red error, ask a helper — PyGame probably needs installing again.

---

## 🗺️ The whole adventure — 10 sessions

Our course comes in **three parts**:

| Part | Sessions | What you'll do |
|------|----------|----------------|
| 🟢 **Part 1: Learn to code + first game** | 1–5 | Learn Python, then build Space Defender with simple shapes |
| 🎨 **Part 2: Make it beautiful** | 6–7 | Swap shapes for real pictures, and make them move and explode |
| 🍄 **Part 3: A brand new game** | 8–10 | Build Coin Quest — a jumping platformer with gravity |

Here's every session at a glance:

| # | Session | What you'll learn | What you'll build |
|---|---------|-------------------|-------------------|
| 1 | 🐍 Hello, Python! | print, variables, input, if/else, loops, functions | A number-guessing game |
| 2 | 🪟 A Window & a Ship | the game loop, colors, coordinates, drawing shapes | Your ship on screen |
| 3 | 🕹️ Move & Shoot | keyboard control, lists, firing lasers | A ship that flies and shoots |
| 4 | 👾 Enemies & Score | random, timers, collisions, showing text | A real game with a score |
| 5 | ❤️ Lives & Game Over | game states, sound, restarting | **Space Defender — finished!** |
| 6 | 🖼️ Real Pictures | loading images, blitting, scrolling backgrounds | The same game, with real art |
| 7 | ✨ Animation | frame-by-frame animation, explosions | Everything comes alive |
| 8 | 🦘 Gravity & Jumping | velocity, gravity, jumping | A hero who jumps |
| 9 | 🧱 Platforms | tile maps, landing on platforms, running | A real level to explore |
| 10 | 🪙 Coins & Camera | collecting items, a camera, winning | **Coin Quest — finished!** |

---

## 📏 How to read this guide

Each session has the same friendly shape:

- 🎯 **Today's mission** — what you'll be able to do by the end
- 🧠 **New ideas** — each new concept, explained simply with a mini-example
- 🕹️ **Try it yourself** — a fun activity or experiment
- ✅ **The full code** — the complete program, ready to run

> 💡 **Golden rule: type the code yourself!**
> Don't copy-paste. When you type, you'll make little mistakes — and *fixing* those mistakes is exactly how you learn to code. Every programmer on Earth started by hunting typos. It's part of the fun.

Ready? Let's make some games! 👇

---

# 🐍 SESSION 1 — Hello, Python! (2 hours)

### 🎯 Today's mission

Before we can make games, we need to speak the computer's language. By the end of today you can:

- ✅ Make the computer show messages with `print()`
- ✅ Store information in **variables**
- ✅ Ask the player questions with `input()`
- ✅ Do math, and understand why `int()` matters
- ✅ Make the computer **decide** things with `if`
- ✅ **Repeat** things with loops
- ✅ Build your very first game!

---

### 🧠 New idea 1: `print()` — talk to the screen

`print()` shows a message. Whatever you put inside the quotes appears on the screen:

```python
print("Hello world!")
print("I am learning Python 🎮")
```

**Try changing the words** inside the quotes and run it again. The computer says whatever you tell it!

---

### 🧠 New idea 2: Variables — boxes that remember things

A **variable** is like a labelled box. You put something in it, and Python remembers it:

```python
name = "Sara"
age = 12
print(name)      # shows: Sara
print(age)       # shows: 12
```

Think of `name` as a box with the word "Sara" inside. Whenever you say `name`, Python opens the box and uses what's inside.

---

### 🧠 New idea 3: `input()` — ask the player

`input()` lets the player type an answer:

```python
player_name = input("What is your name? ")
print("Welcome, " + player_name + "!")
```

The `+` sign **glues words together**. If the player types "Amir", the computer says "Welcome, Amir!"

---

### 🧠 New idea 4: Math — and a sneaky trap! 🪤

Python is great at math:

```python
a = 10
b = 3
print(a + b)    # 13
print(a * b)    # 30  (* means times)
print(a - b)    # 7
```

**But watch out!** `input()` always gives you *text*, even if the player types a number. Text can't do math. So we convert it into a real number with `int()`:

```python
number = input("Give me a number: ")
number = int(number)          # turn text into a real number
print("Your number doubled is:", number * 2)
```

> 🪤 **The #1 beginner trap:** forgetting `int()`. If your math gives a weird error, this is almost always why!

---

### 🧠 New idea 5: `if` / `else` — making decisions

Computers can choose what to do:

```python
age = 12
if age >= 13:
    print("You are a teenager!")
else:
    print("You are still a kid — cool!")
```

The `>=` means "greater than or equal to". If the test is **true**, Python runs the first part. If it's **false**, it runs the `else` part.

Need more choices? Use `elif` (short for "else if"):

```python
score = 75
if score >= 90:
    print("Grade: A")
elif score >= 70:
    print("Grade: B")
else:
    print("Keep practicing!")
```

---

### 🧠 New idea 6: Loops — repeating things

A **`for` loop** repeats something a set number of times:

```python
for i in range(5):
    print("Countdown:", 5 - i)
print("Blast off! 🚀")
```

A **`while` loop** repeats *until* something changes:

```python
lives = 3
while lives > 0:
    print("Lives left:", lives)
    lives = lives - 1
print("Game over!")
```

> 🎮 That little `while lives > 0` loop is the secret heartbeat of **every** video game ever made. Remember it!

---

### 🧠 New idea 7: Functions — your own commands

A **function** is a command you invent yourself:

```python
def greet(player):
    print("Hello " + player + ", ready to play?")

greet("Amine")     # Hello Amine, ready to play?
greet("Lina")      # Hello Lina, ready to play?
```

You write it once, then use it as many times as you like. `random` is a built-in toolbox that lets the computer pick random numbers — perfect for games!

---

### 🕹️ Try it yourself: Guess the Number

Let's put it all together into a real game! The computer picks a secret number, and you try to guess it. It tells you if you're too high or too low.

This game uses **everything** you learned today: variables, input, `int()`, `if`/`elif`/`else`, a `while` loop, and a function.

---

### ✅ Session 1 — The full code

> 📄 Save this as `session_01.py` and run it. Can you guess the number in fewer tries each time?

```python
import random

def welcome():
    print("=================================")
    print("   🎯 GUESS THE NUMBER GAME")
    print("=================================")
    print("I picked a number between 1 and 20.")
    print("Can you guess it?")
    print()

# Show the welcome message
welcome()

# Computer picks a secret number
secret  = random.randint(1, 20)
guesses = 0
found   = False

# Keep asking until the player guesses right
while not found:
    guess = input("Your guess: ")
    guess = int(guess)
    guesses = guesses + 1

    if guess == secret:
        found = True
        print("🎉 YES! You got it!")
        print("It took you", guesses, "guesses.")
    elif guess < secret:
        print("Too low! Try higher. ⬆️")
    else:
        print("Too high! Try lower. ⬇️")

print("Thanks for playing!")
```

🎉 **You made your first game!** Next time, we open a real game window.

---

# 🪟 SESSION 2 — A Window & a Ship (2 hours)

### 🎯 Today's mission

Time for real PyGame! By the end of today you can:

- ✅ Open a game window
- ✅ Understand the **game loop** (a game's heartbeat)
- ✅ Fill the screen with color
- ✅ Understand screen **coordinates**
- ✅ Draw your spaceship on the screen

---

### 🧠 New idea 1: Starting PyGame & opening a window

Every PyGame program starts the same way:

```python
import pygame
pygame.init()                                    # wake up PyGame

screen = pygame.display.set_mode((800, 600))     # a window 800 wide, 600 tall
pygame.display.set_caption("Space Defender")     # the window's title
```

---

### 🧠 New idea 2: The game loop — a game's heartbeat 💓

A game isn't like a normal program that runs once and stops. A game does the same three things **over and over, 60 times a second**:

```
1. CHECK   →   did the player press a key? click the X?
2. UPDATE  →   move everything a tiny bit
3. DRAW    →   paint the new picture on screen
```

This "loop" is what makes games feel alive. In code:

```python
running = True
while running:
    for event in pygame.event.get():         # 1. CHECK
        if event.type == pygame.QUIT:        # clicked the X?
            running = False

    screen.fill(SPACE_BLUE)                  # 3. DRAW the background
    pygame.display.flip()                    # show the new picture
    clock.tick(60)                           # wait, so it runs 60x/second
```

---

### 🧠 New idea 3: Colors are numbers 🎨

In PyGame, every color is three numbers: **(Red, Green, Blue)**. Each goes from 0 to 255.

```python
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 100)
SPACE_BLUE = (10, 10, 40)     # a very dark blue, like deep space
```

**Experiment!** Try `(255, 0, 0)` for red, or make up your own color.

---

### 🧠 New idea 4: Coordinates — where things go 📍

The screen is like graph paper. Every spot has an **(x, y)** address:

- **x** goes across → (bigger = more to the right)
- **y** goes down ↓ (bigger = further DOWN)

> 🤔 **Surprise!** The top-left corner is `(0, 0)`. And `y` gets bigger as you go **down**, not up. This confuses everyone at first — that's normal!

---

### 🧠 New idea 5: Drawing shapes

We'll build our ship out of simple shapes. A rectangle needs a position and a size:

```python
pygame.draw.rect(screen, GREEN, (x, y, width, height))
```

A polygon (like a triangle) is a list of corner points:

```python
pygame.draw.polygon(screen, GREEN, [
    (player_x, player_y),                          # bottom-left
    (player_x + player_width, player_y),           # bottom-right
    (player_x + player_width // 2, player_y - 25)  # the pointy top
])
```

Together, a rectangle + a triangle nose = a spaceship! 🚀

---

### 🕹️ Try it yourself

Get your ship drawn near the bottom-center of the screen. Then experiment: change its color, make it bigger, move it around by changing `player_x` and `player_y`.

---

### ✅ Session 2 — The full code

> 📄 Save as `session_02.py`. A window opens with your green ship near the bottom. It can't move yet — that's next time!

```python
import pygame

pygame.init()

WIDTH  = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Defender")
clock = pygame.time.Clock()

# Colors
SPACE_BLUE = (10, 10, 40)
GREEN      = (0, 255, 100)

# ---- PLAYER (the spaceship) ----
player_width  = 60
player_height = 40
player_x = WIDTH // 2 - player_width // 2   # centered
player_y = HEIGHT - 80                       # near the bottom

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Draw
    screen.fill(SPACE_BLUE)

    # Draw the spaceship as a green rectangle
    pygame.draw.rect(screen, GREEN, (player_x, player_y, player_width, player_height))
    # A little "nose" triangle on top of the ship
    pygame.draw.polygon(screen, GREEN, [
        (player_x, player_y),
        (player_x + player_width, player_y),
        (player_x + player_width // 2, player_y - 25)
    ])

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
```

---

# 🕹️ SESSION 3 — Move & Shoot (2 hours)

### 🎯 Today's mission

Now the ship comes to life! By the end of today you can:

- ✅ Move your ship with the arrow keys
- ✅ Keep it from flying off the screen
- ✅ Store many things in a **list**
- ✅ Shoot lasers with the spacebar!

---

### 🧠 New idea 1: Reading the keyboard

`pygame.key.get_pressed()` tells you which keys are being **held down** right now:

```python
keys = pygame.key.get_pressed()
if keys[pygame.K_LEFT]:
    player_x = player_x - player_speed     # move left
if keys[pygame.K_RIGHT]:
    player_x = player_x + player_speed     # move right
```

Because this runs every frame, holding a key makes the ship glide smoothly. The `player_speed` variable controls how fast.

---

### 🧠 New idea 2: Boundaries — stay on screen!

Without limits, the ship flies off and disappears. We stop it with `if` checks:

```python
if player_x < 0:
    player_x = 0                              # don't go past the left edge
if player_x > WIDTH - player_width:
    player_x = WIDTH - player_width           # don't go past the right edge
```

> 🐛 **Fun experiment:** Try the game *without* these lines first. Fly off the edge and watch the ship vanish! Then add the lines. You'll never forget why they matter.

---

### 🧠 New idea 3: Lists — hold many things

A **list** is a box that holds lots of things at once. Perfect for lasers, because you can shoot many!

```python
lasers = []                    # start with an empty list
lasers.append([400, 500])      # add a laser at position (400, 500)
lasers.append([412, 380])      # add another one
# lasers is now: [[400, 500], [412, 380]]
```

`.append()` means "add to the end". Each laser is itself a little list: `[x, y]`.

---

### 🧠 New idea 4: A single key **press** (not held)

For shooting, we don't want 60 lasers per second! We want **one laser per press**. That's a `KEYDOWN` *event*:

```python
if event.type == pygame.KEYDOWN:
    if event.key == pygame.K_SPACE:
        lasers.append([player_x + player_width // 2, player_y - 10])
```

> 🔑 **Key difference:**
> - `get_pressed()` = "is the key held down?" (great for moving)
> - `KEYDOWN` event = "was the key just tapped?" (great for shooting)

---

### 🧠 New idea 5: Moving and cleaning up the lasers

Every frame, we move each laser up, and delete ones that fly off the top:

```python
for laser in lasers:
    laser[1] = laser[1] - laser_speed          # move up (remember: up is minus!)

# keep only the lasers still on screen
lasers = [laser for laser in lasers if laser[1] > -30]
```

> 🧹 That cleanup line is important! Without it, the list grows forever and the game slows to a crawl. Always tidy up things you don't need.

---

### 🕹️ Try it yourself

Fly around with the arrows and fire lasers with the spacebar. Change `laser_speed` to make faster or slower shots. Change `player_speed` to make a zippier ship.

---

### ✅ Session 3 — The full code

> 📄 Save as `session_03.py`. **Controls:** ← → to move, SPACE to shoot.

```python
import pygame

pygame.init()

WIDTH  = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Defender")
clock = pygame.time.Clock()

SPACE_BLUE = (10, 10, 40)
GREEN      = (0, 255, 100)
YELLOW = (255, 255, 0)

# Player
player_width  = 60
player_height = 40
player_x = WIDTH // 2 - player_width // 2
player_y = HEIGHT - 80
player_speed = 6

# Lasers — a list of [x, y] positions
lasers = []
laser_speed = 8

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        # Shoot when SPACE is pressed
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                laser_x = player_x + player_width // 2
                laser_y = player_y - 25
                lasers.append([laser_x, laser_y])

    # Movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player_x = player_x - player_speed
    if keys[pygame.K_RIGHT]:
        player_x = player_x + player_speed

    if player_x < 0:
        player_x = 0
    if player_x > WIDTH - player_width:
        player_x = WIDTH - player_width

    # Move lasers up
    for laser in lasers:
        laser[1] = laser[1] - laser_speed

    # Remove lasers that went off the top
    lasers = [laser for laser in lasers if laser[1] > 0]

    # ---- DRAW ----
    screen.fill(SPACE_BLUE)

    # Ship
    pygame.draw.rect(screen, GREEN, (player_x, player_y, player_width, player_height))
    pygame.draw.polygon(screen, GREEN, [
        (player_x, player_y),
        (player_x + player_width, player_y),
        (player_x + player_width // 2, player_y - 25)
    ])

    # Lasers
    for laser in lasers:
        pygame.draw.rect(screen, YELLOW, (laser[0] - 3, laser[1], 6, 18))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
```

---

# 👾 SESSION 4 — Enemies & Score (2 hours)

### 🎯 Today's mission

A shooter needs something to shoot! By the end of today you can:

- ✅ Make the computer do **random** things
- ✅ Spawn enemies on a **timer**
- ✅ Detect when a laser **hits** an enemy
- ✅ Keep and show a **score**

---

### 🧠 New idea 1: Random enemies

The `random` toolbox makes games unpredictable and fun:

```python
import random
enemy_x = random.randint(0, WIDTH - enemy_size)   # a random spot across the top
enemies.append([enemy_x, -enemy_size])            # start just above the screen
```

`random.randint(0, 100)` gives a random whole number between 0 and 100. Every game will be different!

---

### 🧠 New idea 2: A timer with a counter

We don't want a million enemies at once. We use a counter to spawn one every so often:

```python
spawn_timer = spawn_timer + 1
if spawn_timer > 40:          # every 40 frames (about 2/3 of a second)
    spawn_timer = 0           # reset the counter
    # ... create a new enemy here
```

Since the game runs at 60 frames per second, "40 frames" is a little under a second.

---

### 🧠 New idea 3: Collisions — did they touch? 💥

A **Rect** is an invisible box around a thing. PyGame can instantly tell you if two boxes overlap:

```python
laser_rect = pygame.Rect(laser[0] - 4, laser[1], 8, 24)
enemy_rect = pygame.Rect(enemy[0], enemy[1], enemy_size, enemy_size)

if laser_rect.colliderect(enemy_rect):
    # they touched! remove both and add a point
    lasers.remove(laser)
    enemies.remove(enemy)
    score = score + 1
```

> ⚠️ **Tricky bit:** never change a list while looping through it directly — Python gets confused and skips things! The safe trick is to loop over a *copy* using `lasers[:]` (the `[:]` makes a copy). You'll see this in the full code.

---

### 🧠 New idea 4: Showing text on screen

To show the score, we make a **font**, then "render" (draw) words with it:

```python
font = pygame.font.SysFont("Arial", 30)      # make this ONCE, near the top

score_text = font.render("Score: " + str(score), True, WHITE)
screen.blit(score_text, (10, 10))            # paste it in the top-left corner
```

> 💡 `str(score)` turns the number into text so we can glue it after "Score: ". And `blit` just means "paste this onto the screen here."

---

### 🕹️ Try it yourself

Now it's a real game! Shoot the falling enemies and watch your score climb. Try changing `enemy_speed` or the spawn timer to make it easier or harder.

---

### ✅ Session 4 — The full code

> 📄 Save as `session_04.py`. **Controls:** ← → move, SPACE shoot.

```python
import pygame
import random

pygame.init()

WIDTH  = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Defender")
clock = pygame.time.Clock()

SPACE_BLUE = (10, 10, 40)
GREEN      = (0, 255, 100)
YELLOW     = (255, 255, 0)
RED        = (255, 60, 60)
WHITE = (255, 255, 255)

font = pygame.font.SysFont("Arial", 30)

# Player
player_width  = 60
player_height = 40
player_x = WIDTH // 2 - player_width // 2
player_y = HEIGHT - 80
player_speed = 6

# Lasers
lasers = []
laser_speed = 8

# Enemies
enemies = []
enemy_size  = 40
enemy_speed = 3
spawn_timer = 0

# Score
score = 0

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                laser_x = player_x + player_width // 2
                laser_y = player_y - 25
                lasers.append([laser_x, laser_y])

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player_x = player_x - player_speed
    if keys[pygame.K_RIGHT]:
        player_x = player_x + player_speed
    if player_x < 0:
        player_x = 0
    if player_x > WIDTH - player_width:
        player_x = WIDTH - player_width

    for laser in lasers:
        laser[1] = laser[1] - laser_speed
    lasers = [laser for laser in lasers if laser[1] > 0]

    spawn_timer = spawn_timer + 1
    if spawn_timer > 40:
        spawn_timer = 0
        enemy_x = random.randint(0, WIDTH - enemy_size)
        enemies.append([enemy_x, -enemy_size])

    for enemy in enemies:
        enemy[1] = enemy[1] + enemy_speed
    enemies = [enemy for enemy in enemies if enemy[1] < HEIGHT]

    # ---- COLLISIONS: laser hits enemy ----
    for laser in lasers[:]:            # copy of the list to loop safely
        laser_rect = pygame.Rect(laser[0] - 3, laser[1], 6, 18)
        for enemy in enemies[:]:
            enemy_rect = pygame.Rect(enemy[0], enemy[1], enemy_size, enemy_size)
            if laser_rect.colliderect(enemy_rect):
                # remove both, add score
                if laser in lasers:
                    lasers.remove(laser)
                if enemy in enemies:
                    enemies.remove(enemy)
                score = score + 1
                break

    # ---- DRAW ----
    screen.fill(SPACE_BLUE)

    pygame.draw.rect(screen, GREEN, (player_x, player_y, player_width, player_height))
    pygame.draw.polygon(screen, GREEN, [
        (player_x, player_y),
        (player_x + player_width, player_y),
        (player_x + player_width // 2, player_y - 25)
    ])

    for laser in lasers:
        pygame.draw.rect(screen, YELLOW, (laser[0] - 3, laser[1], 6, 18))

    for enemy in enemies:
        pygame.draw.rect(screen, RED, (enemy[0], enemy[1], enemy_size, enemy_size))

    # Score text
    score_text = font.render("Score: " + str(score), True, WHITE)
    screen.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
```

---

# ❤️ SESSION 5 — Lives & Game Over (2 hours)

### 🎯 Today's mission

Let's make it a *real* game with stakes! By the end of today you can:

- ✅ Give the player **lives**
- ✅ Detect when an enemy hits the player
- ✅ Show a **Game Over** screen
- ✅ Add **sound effects**
- ✅ **Restart** the game
- ✅ **Space Defender is complete!** 🎉

---

### 🧠 New idea 1: Lives

A simple variable tracks how many chances you have left:

```python
lives = 3
# ...when an enemy hits you:
lives = lives - 1
if lives <= 0:
    game_over = True
```

---

### 🧠 New idea 2: Game states — which screen are we on?

A **game state** is just a variable that remembers "are we playing, or is it game over?"

```python
game_over = False

if not game_over:
    # move everything, spawn enemies, check collisions...
else:
    # show the GAME OVER screen instead
```

Everything that *moves* goes inside `if not game_over`. That's why the game freezes when you lose, instead of quitting.

---

### 🧠 New idea 3: Sound effects 🔊

Sounds make a game feel alive. We load them safely, so the game still works even if the sound files are missing:

```python
try:
    shoot_sound = pygame.mixer.Sound("shoot.wav")
except:
    shoot_sound = None

# ...when you shoot:
if shoot_sound:
    shoot_sound.play()
```

> 💡 The `try` / `except` means "try this, but if it fails, don't crash." So no sound files? No problem — the game runs silently. You can add your own `.wav` files later!

---

### 🧠 New idea 4: A reset function to restart

When the player presses `R` after losing, we reset everything back to the start. We put all that setup in one function:

```python
def reset_game():
    global player_x, lasers, enemies, score, lives, game_over
    player_x = WIDTH // 2 - player_width // 2
    lasers = []
    enemies = []
    score = 0
    lives = 3
    game_over = False

reset_game()      # start the first game
```

> 💡 `global` tells the function to change the *real* variables outside it, not private copies. When the player presses `R`, we just call `reset_game()` again!

---

### 🕹️ Try it yourself

Play the finished game! See how high a score you can get before losing all three lives. Press `R` to try again. Then start customizing: change the colors, the speed, the number of lives.

---

### ✅ Session 5 — The full code

> 📄 Save as `session_05.py`. **Controls:** ← → move, SPACE shoot, R restart.
> 🎉 **This is Space Defender, complete!**

```python
import pygame
import random

pygame.init()
pygame.mixer.init()

WIDTH  = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Defender")
clock = pygame.time.Clock()

# Colors
SPACE_BLUE = (10, 10, 40)
GREEN      = (0, 255, 100)
YELLOW     = (255, 255, 0)
RED        = (255, 60, 60)
WHITE = (255, 255, 255)

font     = pygame.font.SysFont("Arial", 30)
big_font = pygame.font.SysFont("Arial", 70)

# ---- Optional sounds (game still works without files) ----
try:
    shoot_sound = pygame.mixer.Sound("shoot.wav")
except:
    shoot_sound = None
try:
    boom_sound = pygame.mixer.Sound("boom.wav")
except:
    boom_sound = None

# ---- Starry background (list of stars) ----
stars = []
for i in range(60):
    star_x = random.randint(0, WIDTH)
    star_y = random.randint(0, HEIGHT)
    stars.append([star_x, star_y])

# Player size (constant)
player_width  = 60
player_height = 40

# ---- A function that resets everything for a new game ----
def reset_game():
    global player_x, player_y, player_speed
    global lasers, laser_speed
    global enemies, enemy_size, enemy_speed, spawn_timer
    global score, lives, game_over

    player_x = WIDTH // 2 - player_width // 2
    player_y = HEIGHT - 80
    player_speed = 6

    lasers = []
    laser_speed = 8

    enemies = []
    enemy_size = 40
    enemy_speed = 3
    spawn_timer = 0

    score = 0
    lives = 3
    game_over = False

# Start the first game
reset_game()

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            # Shoot
            if event.key == pygame.K_SPACE and not game_over:
                lasers.append([player_x + player_width // 2, player_y - 25])
                if shoot_sound:
                    shoot_sound.play()
            # Restart after game over
            if event.key == pygame.K_r and game_over:
                reset_game()

    if not game_over:
        # Move stars down for a scrolling space feel
        for star in stars:
            star[1] = star[1] + 1
            if star[1] > HEIGHT:
                star[1] = 0
                star[0] = random.randint(0, WIDTH)

        # Movement
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player_x = player_x - player_speed
        if keys[pygame.K_RIGHT]:
            player_x = player_x + player_speed
        if player_x < 0:
            player_x = 0
        if player_x > WIDTH - player_width:
            player_x = WIDTH - player_width

        # Lasers
        for laser in lasers:
            laser[1] = laser[1] - laser_speed
        lasers = [laser for laser in lasers if laser[1] > 0]

        # Spawn enemies
        spawn_timer = spawn_timer + 1
        if spawn_timer > 40:
            spawn_timer = 0
            enemy_x = random.randint(0, WIDTH - enemy_size)
            enemies.append([enemy_x, -enemy_size])

        # Move enemies
        for enemy in enemies:
            enemy[1] = enemy[1] + enemy_speed
        enemies = [enemy for enemy in enemies if enemy[1] < HEIGHT]

        # Laser hits enemy
        for laser in lasers[:]:
            laser_rect = pygame.Rect(laser[0] - 3, laser[1], 6, 18)
            for enemy in enemies[:]:
                enemy_rect = pygame.Rect(enemy[0], enemy[1], enemy_size, enemy_size)
                if laser_rect.colliderect(enemy_rect):
                    if laser in lasers:
                        lasers.remove(laser)
                    if enemy in enemies:
                        enemies.remove(enemy)
                    score = score + 1
                    if boom_sound:
                        boom_sound.play()
                    break

        # Enemy hits player
        player_rect = pygame.Rect(player_x, player_y, player_width, player_height)
        for enemy in enemies[:]:
            enemy_rect = pygame.Rect(enemy[0], enemy[1], enemy_size, enemy_size)
            if player_rect.colliderect(enemy_rect):
                enemies.remove(enemy)
                lives = lives - 1
                if lives <= 0:
                    game_over = True

    # ---- DRAW ----
    screen.fill(SPACE_BLUE)

    # Stars
    for star in stars:
        pygame.draw.circle(screen, WHITE, (star[0], star[1]), 2)

    if not game_over:
        # Ship
        pygame.draw.rect(screen, GREEN, (player_x, player_y, player_width, player_height))
        pygame.draw.polygon(screen, GREEN, [
            (player_x, player_y),
            (player_x + player_width, player_y),
            (player_x + player_width // 2, player_y - 25)
        ])

        for laser in lasers:
            pygame.draw.rect(screen, YELLOW, (laser[0] - 3, laser[1], 6, 18))

        for enemy in enemies:
            pygame.draw.rect(screen, RED, (enemy[0], enemy[1], enemy_size, enemy_size))

        score_text = font.render("Score: " + str(score), True, WHITE)
        screen.blit(score_text, (10, 10))
        lives_text = font.render("Lives: " + str(lives), True, WHITE)
        screen.blit(lives_text, (WIDTH - 140, 10))
    else:
        over_text = big_font.render("GAME OVER", True, RED)
        screen.blit(over_text, (WIDTH // 2 - over_text.get_width() // 2, 200))
        final_text = font.render("Final Score: " + str(score), True, WHITE)
        screen.blit(final_text, (WIDTH // 2 - final_text.get_width() // 2, 300))
        restart_text = font.render("Press R to play again", True, YELLOW)
        screen.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, 360))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
```

🏆 **Congratulations — you've built a complete game from scratch!** In the next two sessions, we'll make it *look* amazing with real pictures and animation.

---

# 🖼️ SESSION 6 — Real Pictures (2 hours)

### 🎯 Today's mission

Your game works — now let's make it *look* like a real game! By the end of today you can:

- ✅ Load a picture from a file
- ✅ Draw pictures instead of plain shapes
- ✅ Make a **scrolling** space background
- ✅ Create a feeling of depth with **parallax**

---

### 🎨 First: make the art!

We need some pictures. Instead of downloading them (which can cause copyright trouble), we'll **draw them with code**. There's a special file called `make_assets.py` that creates all the art for you. Run it once:

```bash
python make_assets.py
```

This makes an `assets` folder full of PNG pictures: a ship, aliens, explosions, a hero, tiles, coins, and more. 28 pictures in total!

> 🎨 **Cool bonus:** open any PNG in a paint program, repaint it however you like, and save. The code will still load your new version. Make the game truly *yours*!

---

### 🧠 New idea 1: Loading a picture

To use a picture, we **load** it:

```python
import os

def load(name):
    path = os.path.join("assets", name)      # builds "assets/ship_0.png"
    image = pygame.image.load(path)
    return image.convert_alpha()             # keeps see-through parts see-through

ship_img = load("ship_0.png")
```

Two important helpers:
- `os.path.join` builds the file path correctly on **any** computer (Windows, Mac, Linux).
- `convert_alpha()` keeps the transparent parts transparent, **and** makes drawing much faster. Always use it!

---

### 🧠 New idea 2: Ask the picture how big it is

Instead of guessing sizes, let the picture tell you:

```python
player_width = ship_img.get_width()
player_height = ship_img.get_height()
```

Now if you change the art to a bigger ship, your code still works perfectly. 🎯

---

### 🧠 New idea 3: `blit` — pasting a picture

Remember `draw.rect`? Now we use `blit` instead, which means "paste this picture here":

```python
screen.blit(ship_img, (player_x, player_y))     # was pygame.draw.rect(...)
```

That's the big change: everywhere you drew a rectangle, you now blit a picture!

---

### 🧠 New idea 4: An endless scrolling background 🌌

To make the stars scroll forever, we use a clever trick: draw each star layer **twice**, one right above the other.

```python
far_y = (far_y + 1) % HEIGHT               # move down, wrap around
screen.blit(stars_far, (0, far_y))         # the main copy
screen.blit(stars_far, (0, far_y - HEIGHT)) # a copy right above it
```

As one copy slides off the bottom, its twin is already filling in from the top. The `%` (called *modulo*) makes the number wrap around forever, so it never runs out.

---

### 🧠 New idea 5: Parallax — the illusion of depth ✨

Here's a movie trick: things far away seem to move **slower** than things close up. We use it by scrolling the far stars slowly and the near stars quickly:

```python
FAR_SPEED = 1      # far stars crawl
NEAR_SPEED = 3     # near stars zoom
```

Two little numbers, and suddenly your flat screen has **depth**! This is called **parallax**, and real games use it everywhere.

---

### 🕹️ Try it yourself

Swap in all the art, then try breaking things to learn:
- Remove `.convert_alpha()` → transparent parts turn into ugly black boxes!
- Make both star speeds equal → the depth illusion disappears.

---

### ✅ Session 6 — The full code

> 📄 Save as `session_06.py`. Make sure the `assets` folder is next to it!
> **Controls:** ← → move, SPACE shoot, R restart.

```python
import pygame
import random
import os

pygame.init()
pygame.mixer.init()

WIDTH  = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Defender")
clock = pygame.time.Clock()

SPACE_BLUE = (10, 10, 40)
YELLOW     = (255, 255, 0)
RED        = (255, 60, 60)
WHITE      = (255, 255, 255)

font     = pygame.font.SysFont("Arial", 30)
big_font = pygame.font.SysFont("Arial", 70)

# ---- LOADING IMAGES ----------------------------------------------
# os.path.join builds the path "assets/ship_0.png" correctly on
# Windows, Mac AND Linux. Safer than typing "assets/ship_0.png".
def load(name):
    path = os.path.join("assets", name)
    image = pygame.image.load(path)
    # convert_alpha() keeps the see-through parts see-through
    # AND makes drawing much faster. Always use it!
    return image.convert_alpha()

ship_img  = load("ship_0.png")
enemy_img = load("enemy_0.png")
laser_img = load("laser.png")
stars_far  = load("stars_0.png")
stars_near = load("stars_1.png")

# Ask the image how big it is instead of guessing numbers
player_width  = ship_img.get_width()
player_height = ship_img.get_height()
enemy_size    = enemy_img.get_width()

# ---- BACKGROUND SCROLLING ----------------------------------------
# Two copies of each star layer, stacked. When one scrolls off the
# bottom we jump it back to the top: an endless sky.
# The far layer moves slower -> it looks further away. That trick
# is called PARALLAX.
far_y  = 0
near_y = 0
FAR_SPEED  = 1
NEAR_SPEED = 3


def reset_game():
    global player_x, player_y, player_speed
    global lasers, laser_speed
    global enemies, enemy_speed, spawn_timer
    global score, lives, game_over

    player_x = WIDTH // 2 - player_width // 2
    player_y = HEIGHT - 90
    player_speed = 6

    lasers = []
    laser_speed = 8

    enemies = []
    enemy_speed = 3
    spawn_timer = 0

    score = 0
    lives = 3
    game_over = False


reset_game()

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not game_over:
                lasers.append([player_x + player_width // 2, player_y - 10])
            if event.key == pygame.K_r and game_over:
                reset_game()

    if not game_over:
        # ---- scroll the two star layers ----
        far_y  = (far_y  + FAR_SPEED)  % HEIGHT
        near_y = (near_y + NEAR_SPEED) % HEIGHT

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player_x = player_x - player_speed
        if keys[pygame.K_RIGHT]:
            player_x = player_x + player_speed
        if player_x < 0:
            player_x = 0
        if player_x > WIDTH - player_width:
            player_x = WIDTH - player_width

        for laser in lasers:
            laser[1] = laser[1] - laser_speed
        lasers = [laser for laser in lasers if laser[1] > -30]

        spawn_timer = spawn_timer + 1
        if spawn_timer > 40:
            spawn_timer = 0
            enemy_x = random.randint(0, WIDTH - enemy_size)
            enemies.append([enemy_x, -enemy_size])

        for enemy in enemies:
            enemy[1] = enemy[1] + enemy_speed
        enemies = [enemy for enemy in enemies if enemy[1] < HEIGHT]

        for laser in lasers[:]:
            laser_rect = pygame.Rect(laser[0] - 4, laser[1], 8, 24)
            for enemy in enemies[:]:
                enemy_rect = pygame.Rect(enemy[0], enemy[1], enemy_size, enemy_size)
                if laser_rect.colliderect(enemy_rect):
                    if laser in lasers:
                        lasers.remove(laser)
                    if enemy in enemies:
                        enemies.remove(enemy)
                    score = score + 1
                    break

        player_rect = pygame.Rect(player_x, player_y, player_width, player_height)
        for enemy in enemies[:]:
            enemy_rect = pygame.Rect(enemy[0], enemy[1], enemy_size, enemy_size)
            if player_rect.colliderect(enemy_rect):
                enemies.remove(enemy)
                lives = lives - 1
                if lives <= 0:
                    game_over = True

    # ---- DRAW --------------------------------------------------
    screen.fill(SPACE_BLUE)

    # Each layer is drawn TWICE: once at its position, once above it.
    # That second copy fills the gap as the first scrolls away.
    screen.blit(stars_far,  (0, far_y))
    screen.blit(stars_far,  (0, far_y - HEIGHT))
    screen.blit(stars_near, (0, near_y))
    screen.blit(stars_near, (0, near_y - HEIGHT))

    if not game_over:
        # blit = "paste this image here". No more draw.rect!
        screen.blit(ship_img, (player_x, player_y))

        for laser in lasers:
            screen.blit(laser_img, (laser[0] - 4, laser[1]))

        for enemy in enemies:
            screen.blit(enemy_img, (enemy[0], enemy[1]))

        score_text = font.render("Score: " + str(score), True, WHITE)
        screen.blit(score_text, (10, 10))
        lives_text = font.render("Lives: " + str(lives), True, WHITE)
        screen.blit(lives_text, (WIDTH - 140, 10))
    else:
        over_text = big_font.render("GAME OVER", True, RED)
        screen.blit(over_text, (WIDTH // 2 - over_text.get_width() // 2, 200))
        final_text = font.render("Final Score: " + str(score), True, WHITE)
        screen.blit(final_text, (WIDTH // 2 - final_text.get_width() // 2, 300))
        restart_text = font.render("Press R to play again", True, YELLOW)
        screen.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, 360))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
```

---

# ✨ SESSION 7 — Animation (2 hours)

### 🎯 Today's mission

Still pictures are nice, but *moving* pictures are magic! By the end of today you can:

- ✅ Understand that animation is just a list of pictures
- ✅ Make the ship's engine flicker and aliens wobble
- ✅ Make enemies **explode** when hit! 💥

---

### 🧠 New idea 1: Animation is a flip-book 📖

Have you ever drawn a stick figure in the corner of a notebook, one per page, then flipped through fast to make it move? That's **exactly** how game animation works!

An animation is just a **list of pictures** we show one after another:

```python
ship_frames = [load("ship_0.png"), load("ship_1.png"), load("ship_2.png")]
```

Or, more neatly, using a loop:

```python
ship_frames = [load("ship_%d.png" % i) for i in range(3)]
```

---

### 🧠 New idea 2: A timer to change pictures

At 60 frames per second, flipping every frame is a blur. So we use a timer to slow it down:

```python
anim_timer = anim_timer + 1
if anim_timer >= ANIM_SPEED:      # ANIM_SPEED = 6
    anim_timer = 0
    anim_frame = anim_frame + 1   # move to the next picture
```

With `ANIM_SPEED = 6`, the picture changes 10 times a second — perfect for a flickering rocket engine. 🔥

---

### 🧠 New idea 3: `%` keeps you safe

Our `anim_frame` counter keeps growing: 0, 1, 2, 3, 4... But our list only has 3 pictures! The `%` (modulo) trick folds the number back into range:

```python
pic = ship_frames[anim_frame % len(ship_frames)]
# anim_frame % 3 gives: 0,1,2,0,1,2,0,1,2... forever!
```

This way you **never** get an "index out of range" crash, no matter how big the counter gets. This one line is worth remembering! 🌟

---

### 🧠 New idea 4: Explosions that clean themselves up 💥

When you shoot an enemy, we start an explosion where it was. Each explosion remembers its position and which picture it's showing:

```python
booms.append([enemy_x, enemy_y, 0])       # [x, y, which_frame]

for boom in booms[:]:
    boom[2] = boom[2] + 0.25              # count up slowly
    if boom[2] >= len(boom_frames):
        booms.remove(boom)               # finished → remove it

# to draw it, int() picks the picture number:
screen.blit(boom_frames[int(boom[2])], (boom[0], boom[1]))
```

The `0.25` makes each explosion picture last 4 frames. `int(2.75)` becomes `2` to pick a picture. Same tidy-up habit as the lasers — remove what you don't need!

---

### 🕹️ Try it yourself

- Set `ANIM_SPEED = 1` → super-fast flickering. Then `30` → a slow slideshow. Find what looks best!
- Change `0.25` to `0.05` for a slow-motion explosion.

---

### ✅ Session 7 — The full code

> 📄 Save as `session_07.py`. Now everything moves and explodes!
> **Controls:** ← → move, SPACE shoot, R restart.

```python
import pygame
import random
import os

pygame.init()
pygame.mixer.init()

WIDTH  = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Defender")
clock = pygame.time.Clock()

SPACE_BLUE = (10, 10, 40)
YELLOW     = (255, 255, 0)
RED        = (255, 60, 60)
WHITE      = (255, 255, 255)

font     = pygame.font.SysFont("Arial", 30)
big_font = pygame.font.SysFont("Arial", 70)


def load(name):
    return pygame.image.load(os.path.join("assets", name)).convert_alpha()


# ---- ANIMATION FRAMES --------------------------------------------
# An animation is just a LIST of pictures. We show them one after
# another, then start again. Exactly like a flip-book.
ship_frames  = [load("ship_%d.png" % i)  for i in range(3)]
enemy_frames = [load("enemy_%d.png" % i) for i in range(4)]
boom_frames  = [load("boom_%d.png" % i)  for i in range(4)]
laser_img    = load("laser.png")
stars_far    = load("stars_0.png")
stars_near   = load("stars_1.png")

player_width  = ship_frames[0].get_width()
player_height = ship_frames[0].get_height()
enemy_size    = enemy_frames[0].get_width()

# These two variables drive EVERY animation in the game.
# anim_timer counts frames; anim_frame is which picture to show.
anim_timer = 0
anim_frame = 0
ANIM_SPEED = 6           # change picture every 6 game frames

far_y  = 0
near_y = 0


def reset_game():
    global player_x, player_y, player_speed
    global lasers, laser_speed
    global enemies, enemy_speed, spawn_timer
    global booms
    global score, lives, game_over

    player_x = WIDTH // 2 - player_width // 2
    player_y = HEIGHT - 90
    player_speed = 6

    lasers = []
    laser_speed = 8

    enemies = []
    enemy_speed = 3
    spawn_timer = 0

    # each boom is [x, y, which_frame]
    booms = []

    score = 0
    lives = 3
    game_over = False


reset_game()

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not game_over:
                lasers.append([player_x + player_width // 2, player_y - 10])
            if event.key == pygame.K_r and game_over:
                reset_game()

    if not game_over:
        # ---- ONE timer drives all the animations ----
        anim_timer = anim_timer + 1
        if anim_timer >= ANIM_SPEED:
            anim_timer = 0
            anim_frame = anim_frame + 1        # next picture

        far_y  = (far_y  + 1) % HEIGHT
        near_y = (near_y + 3) % HEIGHT

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player_x = player_x - player_speed
        if keys[pygame.K_RIGHT]:
            player_x = player_x + player_speed
        if player_x < 0:
            player_x = 0
        if player_x > WIDTH - player_width:
            player_x = WIDTH - player_width

        for laser in lasers:
            laser[1] = laser[1] - laser_speed
        lasers = [laser for laser in lasers if laser[1] > -30]

        spawn_timer = spawn_timer + 1
        if spawn_timer > 40:
            spawn_timer = 0
            enemy_x = random.randint(0, WIDTH - enemy_size)
            enemies.append([enemy_x, -enemy_size])

        for enemy in enemies:
            enemy[1] = enemy[1] + enemy_speed
        enemies = [enemy for enemy in enemies if enemy[1] < HEIGHT]

        for laser in lasers[:]:
            laser_rect = pygame.Rect(laser[0] - 4, laser[1], 8, 24)
            for enemy in enemies[:]:
                enemy_rect = pygame.Rect(enemy[0], enemy[1], enemy_size, enemy_size)
                if laser_rect.colliderect(enemy_rect):
                    if laser in lasers:
                        lasers.remove(laser)
                    if enemy in enemies:
                        enemies.remove(enemy)
                    # start an explosion where the enemy was
                    booms.append([enemy[0] - 10, enemy[1] - 10, 0])
                    score = score + 1
                    break

        # ---- advance the explosions ----
        # Each boom counts up. At the last picture it is removed.
        for boom in booms[:]:
            boom[2] = boom[2] + 0.25          # slower than the game
            if boom[2] >= len(boom_frames):
                booms.remove(boom)

        player_rect = pygame.Rect(player_x, player_y, player_width, player_height)
        for enemy in enemies[:]:
            enemy_rect = pygame.Rect(enemy[0], enemy[1], enemy_size, enemy_size)
            if player_rect.colliderect(enemy_rect):
                enemies.remove(enemy)
                booms.append([enemy[0] - 10, enemy[1] - 10, 0])
                lives = lives - 1
                if lives <= 0:
                    game_over = True

    # ---- DRAW --------------------------------------------------
    screen.fill(SPACE_BLUE)
    screen.blit(stars_far,  (0, far_y))
    screen.blit(stars_far,  (0, far_y - HEIGHT))
    screen.blit(stars_near, (0, near_y))
    screen.blit(stars_near, (0, near_y - HEIGHT))

    if not game_over:
        # % (modulo) keeps the number inside the list.
        # 0,1,2,0,1,2,0,1,2... forever, and never crashes.
        ship_pic = ship_frames[anim_frame % len(ship_frames)]
        screen.blit(ship_pic, (player_x, player_y))

        for laser in lasers:
            screen.blit(laser_img, (laser[0] - 4, laser[1]))

        enemy_pic = enemy_frames[anim_frame % len(enemy_frames)]
        for enemy in enemies:
            screen.blit(enemy_pic, (enemy[0], enemy[1]))

        # int() turns 2.75 into 2 so we can pick a picture
        for boom in booms:
            screen.blit(boom_frames[int(boom[2])], (boom[0], boom[1]))

        score_text = font.render("Score: " + str(score), True, WHITE)
        screen.blit(score_text, (10, 10))
        lives_text = font.render("Lives: " + str(lives), True, WHITE)
        screen.blit(lives_text, (WIDTH - 140, 10))
    else:
        for boom in booms:
            screen.blit(boom_frames[int(boom[2])], (boom[0], boom[1]))
        over_text = big_font.render("GAME OVER", True, RED)
        screen.blit(over_text, (WIDTH // 2 - over_text.get_width() // 2, 200))
        final_text = font.render("Final Score: " + str(score), True, WHITE)
        screen.blit(final_text, (WIDTH // 2 - final_text.get_width() // 2, 300))
        restart_text = font.render("Press R to play again", True, YELLOW)
        screen.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, 360))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
```

🎉 **Space Defender now looks like a real arcade game!** Next, we start something completely new: a jumping platformer.

---

# 🦘 SESSION 8 — Gravity & Jumping (2 hours)

### 🎯 Today's mission

> 🎊 **New game time!** Space Defender is finished. Now we build **Coin Quest**, a jumping platformer — and the big new idea is **gravity**.

By the end of today you can:

- ✅ Understand **velocity** (how fast something moves)
- ✅ Make things fall with **gravity**
- ✅ Make your hero **jump**!

---

### 🧠 New idea 1: Velocity — speed with direction

**Velocity** is just "how fast something is moving right now". For jumping, we track up/down speed in a variable called `hero_vy` (the "v" is for velocity, "y" because it's the up/down direction):

```python
hero_vy = 0     # not moving up or down yet
```

> ⬆️⬇️ **Remember:** on the screen, **up is negative** and **down is positive** (because y grows downward). A negative `hero_vy` means "moving up".

---

### 🧠 New idea 2: Gravity — the whole trick in 2 lines! 🍎

Here's the secret that surprises everyone. Gravity is just: "each frame, fall a tiny bit faster than last frame." That's it. Two lines:

```python
hero_vy = hero_vy + GRAVITY     # 1) speed up downwards a little
hero_y  = hero_y  + hero_vy     # 2) move by that speed
```

With `GRAVITY = 0.8`, the hero falls slowly at first, then faster and faster — exactly like a real falling object! You didn't program a curve; it just *happens*. 🤯

---

### 🧠 New idea 3: Jumping — one push upward

A jump is a single upward shove. We set `hero_vy` to a big negative number:

```python
JUMP_POWER = -15

if event.key == pygame.K_SPACE and on_ground:
    hero_vy = JUMP_POWER          # launch upward!
```

Then gravity immediately starts pulling it back: -15, -14.2, -13.4... slowing down, stopping at the top, then falling. The beautiful jump arc happens all by itself! ✨

---

### 🧠 New idea 4: Only jump when on the ground

Without a check, you could jump forever in mid-air (a bug some games actually make on purpose!). We use an `on_ground` variable:

```python
on_ground = False
if hero_y + hero_h >= GROUND_Y:    # feet touching the ground?
    hero_y = GROUND_Y - hero_h     # place feet exactly on the ground
    hero_vy = 0                    # stop falling
    on_ground = True               # now jumping is allowed
```

---

### 🕹️ Try it yourself

This is the **dial-twiddling** session — play with the numbers!
- `GRAVITY = 0.2` → floaty moon jump 🌙
- `GRAVITY = 3` → heavy as an anvil 🔨
- `JUMP_POWER = -30` → super jump!
- Delete `and on_ground` → infinite mid-air jumping (a fun bug!) then put it back.

---

### ✅ Session 8 — The full code

> 📄 Save as `session_08.py`. Your hero can run and jump on flat ground!
> **Controls:** ← → (or A/D) to move, SPACE (or ↑) to jump.

```python
import pygame
import os

pygame.init()

WIDTH  = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Coin Quest")
clock = pygame.time.Clock()

WHITE = (255, 255, 255)
font  = pygame.font.SysFont("Arial", 28)


def load(name):
    return pygame.image.load(os.path.join("assets", name)).convert_alpha()


hero_img  = load("hero_0.png")
bg_hills  = load("bg_hills.png")
grass_img = load("tile_grass.png")

TILE = 40
GROUND_Y = HEIGHT - TILE * 2       # the top of the grass

# ---- THE HERO ----------------------------------------------------
hero_w = hero_img.get_width()
hero_h = hero_img.get_height()
hero_x = 100
hero_y = GROUND_Y - hero_h

# VELOCITY = how fast something is moving right now.
# hero_vy is up/down speed. Negative = going UP (remember: y grows down!)
hero_vy = 0
hero_speed = 5

# ---- THE TWO MAGIC NUMBERS ---------------------------------------
# GRAVITY is added to hero_vy every single frame. That is ALL
# gravity is: "fall a little bit faster than last frame".
GRAVITY    = 0.8
JUMP_POWER = -15        # negative because up is negative!

on_ground = False

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            # You can only jump if your feet are on something!
            if event.key in (pygame.K_SPACE, pygame.K_UP) and on_ground:
                hero_vy = JUMP_POWER

    # ---- LEFT / RIGHT ----
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        hero_x = hero_x - hero_speed
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        hero_x = hero_x + hero_speed

    if hero_x < 0:
        hero_x = 0
    if hero_x > WIDTH - hero_w:
        hero_x = WIDTH - hero_w

    # ---- GRAVITY: the whole trick, in two lines ----
    hero_vy = hero_vy + GRAVITY     # 1) speed up downwards
    hero_y  = hero_y  + hero_vy     # 2) move by that speed

    # ---- LANDING ----
    on_ground = False
    if hero_y + hero_h >= GROUND_Y:
        hero_y = GROUND_Y - hero_h  # put feet exactly on the grass
        hero_vy = 0                 # stop falling
        on_ground = True

    # ---- DRAW ----
    screen.blit(bg_hills, (0, 0))

    # a floor of grass tiles all the way across
    for x in range(0, WIDTH, TILE):
        screen.blit(grass_img, (x, GROUND_Y))
        screen.blit(grass_img, (x, GROUND_Y + TILE))

    screen.blit(hero_img, (hero_x, hero_y))

    tip = font.render("SPACE = jump    ARROWS = move", True, WHITE)
    screen.blit(tip, (10, 10))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
```

---

# 🧱 SESSION 9 — Platforms (2 hours)

### 🎯 Today's mission

Flat ground is boring. Let's build a real level with platforms to jump between! By the end of today you can:

- ✅ Build a level from a **text map**
- ✅ Land on platforms correctly
- ✅ Make your hero face left/right and **run**

---

### 🧠 New idea 1: Levels made of letters 🗺️

Here's a magical trick: we draw the whole level using letters in a list!

```python
LEVEL = [
    "..........GGG.......",
    "....GGG.............",
    "GGGGGGGGGGGGGGGGGGGG",
]
```

- `G` = a grass block
- `D` = a dirt block
- `.` = empty air

Want a platform somewhere? Just change a `.` to a `G`! This is how real game designers build levels — no fancy tools needed.

---

### 🧠 New idea 2: Turn letters into blocks (once!)

At the start, we read the map and make a solid rectangle for each block. We do this **once**, not every frame (that would be slow):

```python
solids = []
for row_number, row in enumerate(LEVEL):
    for col_number, letter in enumerate(row):
        if letter in ("G", "D"):
            x = col_number * TILE
            y = row_number * TILE
            solids.append(pygame.Rect(x, y, TILE, TILE))
```

`enumerate` gives us both the position number **and** the letter as we go through — very handy!

---

### 🧠 New idea 3: 🔑 THE GOLDEN RULE of collision

This is the trickiest — and most important — idea in the whole course. When checking if the hero hits a block, do it **one direction at a time**:

**First** move sideways and fix sideways bumps. **Then** move up/down and fix up/down bumps.

```python
# 1) SIDEWAYS first
hero_x = hero_x + move_x
# ...check blocks: if hit while moving right, stop at the block's left edge...

# 2) THEN up and down
hero_vy = hero_vy + GRAVITY
hero_y = hero_y + hero_vy
# ...check blocks: if falling and hit, land on top (on_ground = True)...
```

> 🔑 **Why separate them?** If you move both directions at once and hit a corner, the computer can't tell *which* way caused the bump — you get sticky walls and glitchy jumps. Fixing one direction at a time makes each bump obvious and simple. Real games all do this!

---

### 🧠 New idea 4: "Coyote time" — a jump that always works

Here's a sneaky bug you'd hit without this: when the hero rests on a platform, gravity pulls it down ~1 pixel every frame, and the collision snaps it back. This makes `on_ground` flicker on-and-off super fast — so your jump only works **half the time**, and the jump picture flickers while standing still!

The fix is called **coyote time**: after touching the ground, stay "on ground" for a few extra frames:

```python
if landed:
    ground_timer = 6                       # frames of grace
elif ground_timer > 0:
    ground_timer = ground_timer - 1
on_ground = ground_timer > 0
```

> 🎮 Famous games like Mario and Celeste all use this! It's also why you can sometimes jump a split-second *after* running off a ledge. Neat, right?

---

### 🧠 New idea 5: Facing the right way

When the hero walks left, we flip the picture so it faces left. One drawing, both directions!

```python
if not facing_right:
    pic = pygame.transform.flip(pic, True, False)   # mirror it
```

And we pick the right picture for what the hero is doing:

```python
if not on_ground:      pic = hero_frames[5]                  # jumping
elif is_moving:        pic = hero_frames[1 + anim_frame % 4] # running
else:                  pic = hero_frames[0]                  # standing still
```

---

### 🕹️ Try it yourself

Design your own level! Edit the `LEVEL` letters — add platforms, make a staircase, build a tricky jump. Then try breaking the golden rule (merge the two collision checks into one) and watch the hero get stuck on walls.

---

### ✅ Session 9 — The full code

> 📄 Save as `session_09.py`. A real level with platforms to explore!
> **Controls:** ← → (or A/D) move, SPACE (or ↑) jump.

```python
import pygame
import os

pygame.init()

WIDTH  = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Coin Quest")
clock = pygame.time.Clock()

WHITE = (255, 255, 255)
font  = pygame.font.SysFont("Arial", 28)


def load(name):
    return pygame.image.load(os.path.join("assets", name)).convert_alpha()


# hero_0 = idle, 1-4 = running, 5 = jumping
hero_frames = [load("hero_%d.png" % i) for i in range(6)]
bg_hills    = load("bg_hills.png")
clouds_img  = load("clouds.png")
grass_img   = load("tile_grass.png")
dirt_img    = load("tile_dirt.png")

TILE = 40

# ---- THE LEVEL MAP ----------------------------------------------
# Draw your level with letters! This is how real games store levels.
#   G = grass block    D = dirt block    . = empty air
# Change any dot to a G and a platform appears there. Try it!
LEVEL = [
    "....................",
    "....................",
    "....................",
    "..........GGG.......",
    "....................",
    "....GGG.............",
    "....................",
    "..............GGG...",
    "....................",
    ".GG.................",
    "....................",
    "........GGG.........",
    "....................",
    "....................",
    "GGGGGGGGGGGGGGGGGGGG",
    "DDDDDDDDDDDDDDDDDDDD",
]

# Turn the letters into a list of solid rectangles ONCE at the start,
# instead of checking letters every frame (that would be slow).
solids = []
tiles_to_draw = []
for row_number, row in enumerate(LEVEL):
    for col_number, letter in enumerate(row):
        if letter in ("G", "D"):
            x = col_number * TILE
            y = row_number * TILE
            solids.append(pygame.Rect(x, y, TILE, TILE))
            tiles_to_draw.append((grass_img if letter == "G" else dirt_img, x, y))

hero_w = hero_frames[0].get_width()
hero_h = hero_frames[0].get_height()
hero_x = 80.0
hero_y = 100.0
hero_vy = 0
hero_speed = 5
GRAVITY    = 0.8
JUMP_POWER = -15
on_ground  = False
ground_timer = 0
facing_right = True
anim_timer = 0
anim_frame = 0

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_SPACE, pygame.K_UP) and on_ground:
                hero_vy = JUMP_POWER
                ground_timer = 0        # can't jump again until we land

    keys = pygame.key.get_pressed()
    move_x = 0
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        move_x = -hero_speed
        facing_right = False
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        move_x = hero_speed
        facing_right = True

    # ---- COLLISION, ONE AXIS AT A TIME -------------------------
    # THE GOLDEN RULE: move sideways, fix sideways. THEN move
    # up/down, fix up/down. Doing both at once makes bugs that
    # are almost impossible to understand!

    # 1) sideways
    hero_x = hero_x + move_x
    hero_rect = pygame.Rect(hero_x, hero_y, hero_w, hero_h)
    for block in solids:
        if hero_rect.colliderect(block):
            if move_x > 0:                     # moving right
                hero_rect.right = block.left   # stop at its left edge
            elif move_x < 0:                   # moving left
                hero_rect.left = block.right
            hero_x = hero_rect.x

    # 2) up and down
    hero_vy = hero_vy + GRAVITY
    hero_y  = hero_y + hero_vy
    hero_rect = pygame.Rect(hero_x, hero_y, hero_w, hero_h)
    landed = False
    for block in solids:
        if hero_rect.colliderect(block):
            if hero_vy > 0:                    # falling DOWN
                hero_rect.bottom = block.top   # land on top
                landed = True
            elif hero_vy < 0:                  # jumping UP
                hero_rect.top = block.bottom   # bonk your head
            hero_vy = 0
            hero_y = hero_rect.y

    # "Coyote time": stay on_ground for a few frames after touching down.
    # Gravity sinks us 0.8px then snaps back EVERY frame, so without this
    # on_ground flickers and the jump only works half the time.
    if landed:
        ground_timer = 6
    elif ground_timer > 0:
        ground_timer = ground_timer - 1
    on_ground = ground_timer > 0

    if hero_x < 0:
        hero_x = 0
    if hero_x > WIDTH - hero_w:
        hero_x = WIDTH - hero_w
    if hero_y > HEIGHT + 200:                  # fell off the world
        hero_x, hero_y, hero_vy = 80.0, 100.0, 0

    # ---- PICK THE RIGHT PICTURE --------------------------------
    anim_timer = anim_timer + 1
    if anim_timer >= 5:
        anim_timer = 0
        anim_frame = anim_frame + 1

    if not on_ground:
        pic = hero_frames[5]                       # jumping
    elif move_x != 0:
        pic = hero_frames[1 + anim_frame % 4]      # running: 1,2,3,4
    else:
        pic = hero_frames[0]                       # standing still

    # flip() mirrors the picture. One drawing, both directions!
    if not facing_right:
        pic = pygame.transform.flip(pic, True, False)

    # ---- DRAW ----
    screen.blit(bg_hills, (0, 0))
    screen.blit(clouds_img, (0, 0))
    for img, x, y in tiles_to_draw:
        screen.blit(img, (x, y))
    screen.blit(pic, (hero_x, hero_y))

    tip = font.render("Land on the platforms!", True, WHITE)
    screen.blit(tip, (10, 10))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
```

---

# 🪙 SESSION 10 — Coins & Camera (2 hours)

### 🎯 Today's mission

The grand finale! Let's add coins to collect, a camera that follows the hero, and a win screen. By the end of today:

- ✅ Collect spinning coins 🪙
- ✅ Make a **camera** follow the hero through a big level
- ✅ Add a **You Win!** screen
- ✅ **Coin Quest is complete!** 🎉

---

### 🧠 New idea 1: Coins to collect

We add coins to our level map with the letter `c`, then collect them with the same `colliderect` we already know:

```python
hero_rect = pygame.Rect(hero_x, hero_y, hero_w, hero_h)
for coin in coins[:]:
    coin_rect = pygame.Rect(coin[0], coin[1], 24, 24)
    if hero_rect.colliderect(coin_rect):
        coins.remove(coin)      # grab it!
        score = score + 1
```

And the coins **spin** using the same animation trick from Session 7! ✨

---

### 🧠 New idea 2: 🎥 The camera is a magic trick

Our level is wider than the screen. So how do we follow the hero? Here's the secret: **there is no camera. We move the whole world instead!**

```python
camera_x = hero_x - WIDTH // 2      # how far to shift everything

# then EVERY drawing subtracts camera_x:
screen.blit(img, (x - camera_x, y))
```

By subtracting `camera_x` from everything we draw, the world slides past while the hero stays in the middle. That's the entire trick — and it's how most 2D games really work! 🎬

---

### 🧠 New idea 3: Don't let the camera leave the level

We stop the camera at the edges, so you never see past the level:

```python
if camera_x < 0:
    camera_x = 0
if camera_x > LEVEL_WIDTH - WIDTH:
    camera_x = LEVEL_WIDTH - WIDTH
```

---

### 🧠 New idea 4: Parallax again — floating clouds

Remember parallax from Session 6? We use it again! The clouds move slower than the ground, so they feel far away:

```python
screen.blit(clouds_img, (-camera_x * 0.3, 0))   # clouds drift at 30% speed
```

---

### 🧠 New idea 5: Winning the game 🏆

When you've collected every coin, you win!

```python
if score == TOTAL_COINS:
    won = True
```

Then we show a big "YOU WIN!" message, and pressing `R` starts a fresh game.

---

### 🕹️ Try it yourself: Showcase time! 🎉

Design your ultimate level — place coins in tricky spots, build challenging jumps. Then play each other's levels! You now have **two complete games** that are truly your own.

---

### ✅ Session 10 — The full code

> 📄 Save as `session_10.py`. **Controls:** ← → (or A/D) move, SPACE (or ↑) jump, R restart.
> 🏆 **This is Coin Quest, complete!**

```python
import pygame
import os

pygame.init()

WIDTH  = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Coin Quest")
clock = pygame.time.Clock()

WHITE  = (255, 255, 255)
YELLOW = (255, 210, 60)
DARK   = (30, 30, 50)
font     = pygame.font.SysFont("Arial", 28)
big_font = pygame.font.SysFont("Arial", 64)


def load(name):
    return pygame.image.load(os.path.join("assets", name)).convert_alpha()


hero_frames = [load("hero_%d.png" % i) for i in range(6)]
coin_frames = [load("coin_%d.png" % i) for i in range(4)]
bg_hills    = load("bg_hills.png")
clouds_img  = load("clouds.png")
grass_img   = load("tile_grass.png")
dirt_img    = load("tile_dirt.png")

TILE = 40

# ---- A LEVEL WIDER THAN THE SCREEN -------------------------------
#   G = grass   D = dirt   c = coin   . = air
# The screen is 20 tiles wide but this map is 40 - so we need a
# CAMERA to follow the hero.
# Every platform is reachable: a jump clears about 3 tiles up.
LEVEL = [
    "........................................",
    "........................................",
    ".............c...............c..........",
    "..........GGGG..............GGGG........",
    "........................................",
    "....c..............c....................",
    "...GGG............GGGG..................",
    "........................................",
    ".................................c......",
    "..........................GG....GGG.....",
    "......c.................................",
    ".....GGG................................",
    "...............c........................",
    "..............GGG.......c...............",
    "GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG",
    "DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD",
]

LEVEL_WIDTH = len(LEVEL[0]) * TILE

solids = []
tiles_to_draw = []
coin_spots = []
for row_number, row in enumerate(LEVEL):
    for col_number, letter in enumerate(row):
        x = col_number * TILE
        y = row_number * TILE
        if letter in ("G", "D"):
            solids.append(pygame.Rect(x, y, TILE, TILE))
            tiles_to_draw.append((grass_img if letter == "G" else dirt_img, x, y))
        elif letter == "c":
            coin_spots.append((x + 8, y + 8))

hero_w = hero_frames[0].get_width()
hero_h = hero_frames[0].get_height()
GRAVITY    = 0.8
JUMP_POWER = -15
hero_speed = 5


def reset_game():
    global hero_x, hero_y, hero_vy, on_ground, facing_right
    global coins, score, won, anim_timer, anim_frame, camera_x, is_moving
    global ground_timer
    hero_x, hero_y, hero_vy = 80.0, 100.0, 0
    on_ground = False
    ground_timer = 0
    facing_right = True
    is_moving = False
    # a fresh copy of every coin position
    coins = [[x, y] for (x, y) in coin_spots]
    score = 0
    won = False
    anim_timer = 0
    anim_frame = 0
    camera_x = 0


reset_game()
TOTAL_COINS = len(coin_spots)

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_SPACE, pygame.K_UP) and on_ground and not won:
                hero_vy = JUMP_POWER
                ground_timer = 0        # can't jump again until we land
            if event.key == pygame.K_r and won:
                reset_game()

    if not won:
        keys = pygame.key.get_pressed()
        move_x = 0
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            move_x = -hero_speed
            facing_right = False
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            move_x = hero_speed
            facing_right = True
        is_moving = (move_x != 0)   # remember this for the animation

        # sideways first...
        hero_x = hero_x + move_x
        hero_rect = pygame.Rect(hero_x, hero_y, hero_w, hero_h)
        for block in solids:
            if hero_rect.colliderect(block):
                if move_x > 0:
                    hero_rect.right = block.left
                elif move_x < 0:
                    hero_rect.left = block.right
                hero_x = hero_rect.x

        # ...then up and down
        hero_vy = hero_vy + GRAVITY
        hero_y = hero_y + hero_vy
        hero_rect = pygame.Rect(hero_x, hero_y, hero_w, hero_h)
        landed = False
        for block in solids:
            if hero_rect.colliderect(block):
                if hero_vy > 0:
                    hero_rect.bottom = block.top
                    landed = True
                elif hero_vy < 0:
                    hero_rect.top = block.bottom
                hero_vy = 0
                hero_y = hero_rect.y

        # "Coyote time": once we touch ground, stay 'on_ground' for a few
        # frames. Gravity makes us sink 0.8px and snap back EVERY frame, so
        # without this the flag would flicker on/off and the jump would only
        # work half the time. This one idea fixes both the jump AND the
        # flickering animation.
        if landed:
            ground_timer = 6          # frames of grace
        elif ground_timer > 0:
            ground_timer = ground_timer - 1
        on_ground = ground_timer > 0

        if hero_x < 0:
            hero_x = 0
        if hero_x > LEVEL_WIDTH - hero_w:
            hero_x = LEVEL_WIDTH - hero_w
        if hero_y > HEIGHT + 200:
            hero_x, hero_y, hero_vy = 80.0, 100.0, 0

        # ---- COLLECT COINS ----
        hero_rect = pygame.Rect(hero_x, hero_y, hero_w, hero_h)
        for coin in coins[:]:
            coin_rect = pygame.Rect(coin[0], coin[1], 24, 24)
            if hero_rect.colliderect(coin_rect):
                coins.remove(coin)
                score = score + 1
        if score == TOTAL_COINS:
            won = True

        anim_timer = anim_timer + 1
        if anim_timer >= 5:
            anim_timer = 0
            anim_frame = anim_frame + 1

        # ---- THE CAMERA --------------------------------------
        # We never move the camera. We move the WORLD!
        # camera_x is just "how much to shift everything left".
        # Keep the hero in the middle of the screen...
        camera_x = hero_x - WIDTH // 2
        # ...but never show past the edges of the level.
        if camera_x < 0:
            camera_x = 0
        if camera_x > LEVEL_WIDTH - WIDTH:
            camera_x = LEVEL_WIDTH - WIDTH

    # ---- DRAW ----
    screen.blit(bg_hills, (0, 0))
    # the clouds shift a LITTLE (parallax) so they feel far away
    screen.blit(clouds_img, (-camera_x * 0.3, 0))

    # EVERY drawing subtracts camera_x. That is the whole trick.
    for img, x, y in tiles_to_draw:
        if -TILE <= x - camera_x <= WIDTH:      # skip off-screen tiles
            screen.blit(img, (x - camera_x, y))

    coin_pic = coin_frames[anim_frame % len(coin_frames)]
    for coin in coins:
        screen.blit(coin_pic, (coin[0] - camera_x, coin[1]))

    if not on_ground:
        pic = hero_frames[5]                       # jumping
    elif is_moving:
        pic = hero_frames[1 + anim_frame % 4]       # running: 1,2,3,4
    else:
        pic = hero_frames[0]                        # standing still
    if not facing_right:
        pic = pygame.transform.flip(pic, True, False)
    screen.blit(pic, (hero_x - camera_x, hero_y))

    # ---- HUD ----
    label = font.render("Coins: %d / %d" % (score, TOTAL_COINS), True, DARK)
    screen.blit(label, (12, 12))

    if won:
        box = pygame.Surface((520, 180))
        box.set_alpha(220)
        box.fill(DARK)
        screen.blit(box, (WIDTH // 2 - 260, 190))
        win_text = big_font.render("YOU WIN!", True, YELLOW)
        screen.blit(win_text, (WIDTH // 2 - win_text.get_width() // 2, 220))
        sub = font.render("All %d coins collected - press R to play again"
                          % TOTAL_COINS, True, WHITE)
        screen.blit(sub, (WIDTH // 2 - sub.get_width() // 2, 310))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
```

---

# 🎓 You did it! What's next?

**Amazing work!** You've built two complete games from nothing but code. Here are ideas to keep going:

### 🚀 Upgrade Space Defender
- Different enemy types worth different points
- Power-ups (extra lives, double lasers)
- Levels that get faster over time
- A high score saved to a file

### 🍄 Upgrade Coin Quest
- Moving platforms (just change `platform_x` a bit each frame!)
- Enemies to avoid
- A countdown timer
- Multiple levels
- A double-jump (count your jumps!)

### 🎨 Make them yours
- Repaint the art (open the PNGs in a paint program!)
- Add music and more sound effects
- Design a start menu
- Invent your own game with what you've learned!

---

## 🧑‍🏫 Notes for teachers & helpers

- **Let kids type every line themselves.** The typos and the fixing are where real learning happens.
- **Celebrate small wins.** First moving ship, first laser, first jump — stop and cheer each one! 🎉
- **Session 8 (gravity) gets the biggest "wow".** Two lines making a real jump arc genuinely amazes kids. Give it time.
- **Session 9 (collision) is the hardest.** If any session runs long, let it be this one. The golden rule matters more than finishing everything.
- **Every session ends with a program that runs.** Nobody goes home with something broken.
- **Before Session 6,** run `python make_assets.py` and check the `assets` folder appears.

**Happy coding — now go make something awesome! 🚀🎮**
