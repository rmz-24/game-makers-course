# ==================================================================
#  CATCH-UP STARTER  (s13_coin_quest.py)
#  The code is finished EXCEPT for the blanks:  ____
#  Replace every ____ with the right word, number or symbol.
#  Stuck? Hints:
#   Blank group 1: Keep the hero in the MIDDLE of the screen: half the width.
#   Blank group 2: Every drawing SUBTRACTS camera_x... or does it?
#   Blank group 3: When have we collected everything?
#  Check yourself: run it. If it works, you did it!
# ==================================================================

# ==================================================================
#  GAME MAKERS  -  SESSION 13: Coins, Camera & Showcase
#  New ideas: collecting things, a camera (we move the WORLD),
#             a win screen
#  CONTROLS: LEFT / RIGHT arrows (or A / D), SPACE or UP = jump, R = restart
#  RUN IT:  python s13_coin_quest.py              *** GAME 2 DONE ***
#  NEEDS:   the assets folder (next to this file)
# ==================================================================

import pygame
import os

pygame.init()

WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Coin Quest")
clock = pygame.time.Clock()

WHITE = (255, 255, 255)
YELLOW = (255, 210, 60)
DARK = (30, 30, 50)
font = pygame.font.SysFont("Arial", 28)
big_font = pygame.font.SysFont("Arial", 64)


def load(name):
    path = os.path.join("assets", name)
    return pygame.image.load(path).convert_alpha()


hero_frames = [load("hero_%d.png" % i) for i in range(6)]
coin_frames = [load("coin_%d.png" % i) for i in range(4)]
bg_hills = load("bg_hills.png")
clouds_img = load("clouds.png")
grass_img = load("tile_grass.png")
dirt_img = load("tile_dirt.png")

TILE = 40

# ---- A LEVEL WIDER THAN THE SCREEN (40 tiles, the screen shows 20) ----
#   G = grass   D = dirt   c = coin   . = air
# Every platform is reachable. (We checked!)  Make your own!
LEVEL = [
    "........................................",
    "........................................",
    "........................................",
    "........................................",
    "........................................",
    "........................................",
    "........................................",
    "................cc....................c.",
    "...............GGGG..................GGG",
    "..........cc..........c..........c......",
    ".........GGGG........GGG........GGGG....",
    ".....c......................c...........",
    "....GGG.................c..GGGG.........",
    ".............c......c...................",
    "GGGGGGGGGGGGGGGGGGGGGGGG..GGGGGGGGGGGGGG",
    "DDDDDDDDDDDDDDDDDDDDDDDD..DDDDDDDDDDDDDD",
]

LEVEL_WIDTH = len(LEVEL[0]) * TILE

solids = []
tiles_to_draw = []
all_coins = []
for row_number, row in enumerate(LEVEL):
    for col_number, letter in enumerate(row):
        x = col_number * TILE
        y = row_number * TILE
        if letter == "G" or letter == "D":
            solids.append(pygame.Rect(x, y, TILE, TILE))
            if letter == "G":
                tiles_to_draw.append((grass_img, x, y))
            else:
                tiles_to_draw.append((dirt_img, x, y))
        elif letter == "c":
            all_coins.append(pygame.Rect(x + 8, y + 8, 24, 24))

TOTAL_COINS = len(all_coins)
coins = all_coins[:]          # a COPY: we remove from this one as we collect

hero = hero_frames[0].get_rect(topleft=(80, 100))
hero_speed = 5
hero_vy = 0
GRAVITY = 1
JUMP_POWER = -16
MAX_FALL = 20
on_ground = False
facing_right = True
score = 0
won = False
camera_x = 0

anim_timer = 0
anim_frame = 0

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_SPACE, pygame.K_UP) and on_ground and won == False:
                hero_vy = JUMP_POWER
            if event.key == pygame.K_r:
                hero.topleft = (80, 100)
                hero_vy = 0
                coins = all_coins[:]
                score = 0
                won = False

    move_x = 0
    if won == False:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            move_x = -hero_speed
            facing_right = False
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            move_x = hero_speed
            facing_right = True

        # 1) sideways, then 2) up/down  - the golden rule
        hero.x = hero.x + move_x
        for block in solids:
            if hero.colliderect(block):
                if move_x > 0:
                    hero.right = block.left
                elif move_x < 0:
                    hero.left = block.right

        hero_vy = hero_vy + GRAVITY
        if hero_vy > MAX_FALL:
            hero_vy = MAX_FALL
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

        if hero.left < 0:
            hero.left = 0
        if hero.right > LEVEL_WIDTH:
            hero.right = LEVEL_WIDTH
        if hero.top > HEIGHT + 200:            # fell in the pit
            hero.topleft = (80, 100)
            hero_vy = 0

        # ---- COLLECT COINS ----
        for coin in coins[:]:
            if hero.colliderect(coin):
                coins.remove(coin)
                score = score + 1
        if len(coins) == ____:
            won = True

        anim_timer = anim_timer + 1
        if anim_timer >= 5:
            anim_timer = 0
            anim_frame = anim_frame + 1

        # ---- THE CAMERA ----
        # There is no camera! We slide the WORLD the other way.
        camera_x = hero.centerx - ____     # keep the hero in the middle
        if camera_x < 0:
            camera_x = 0                         # don't show past the left edge
        if camera_x > LEVEL_WIDTH - WIDTH:
            camera_x = LEVEL_WIDTH - WIDTH       # ...or the right edge

    # ---- DRAW ----  (EVERY drawing subtracts camera_x. That's the trick.)
    screen.blit(bg_hills, (0, 0))

    # clouds slide slower than the ground = they feel far away (parallax)
    cloud_x = -camera_x * 0.3
    screen.blit(clouds_img, (cloud_x, 0))
    screen.blit(clouds_img, (cloud_x + WIDTH, 0))

    for img, x, y in tiles_to_draw:
        if -TILE <= x - camera_x <= WIDTH:       # skip tiles we can't see
            screen.blit(img, (x - camera_x, y))

    coin_pic = coin_frames[anim_frame % len(coin_frames)]
    for coin in coins:
        screen.blit(coin_pic, (coin.x - camera_x, coin.y))

    if on_ground == False:
        pic = hero_frames[5]
    elif move_x != 0:
        pic = hero_frames[1 + anim_frame % 4]
    else:
        pic = hero_frames[0]
    if facing_right == False:
        pic = pygame.transform.flip(pic, True, False)
    screen.blit(pic, (hero.x ____ camera_x, hero.y))

    label = font.render("Coins: " + str(score) + " / " + str(TOTAL_COINS), True, DARK)
    screen.blit(label, (12, 12))

    if won:
        box = pygame.Surface((520, 180))
        box.set_alpha(220)
        box.fill(DARK)
        screen.blit(box, (WIDTH // 2 - 260, 190))
        win_text = big_font.render("YOU WIN!", True, YELLOW)
        screen.blit(win_text, (WIDTH // 2 - win_text.get_width() // 2, 215))
        sub = font.render("All " + str(TOTAL_COINS) + " coins! Press R to play again", True, WHITE)
        screen.blit(sub, (WIDTH // 2 - sub.get_width() // 2, 310))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
