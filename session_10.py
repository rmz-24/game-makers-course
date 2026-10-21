# ==================================================================
#  COIN QUEST  -  SESSION 10/10   *** THE FINAL GAME ***
#  Coins, camera and winning
# ------------------------------------------------------------------
#  The finished platformer: spinning coins to collect, a camera that
#  follows you through a level wider than the screen, and a win
#  screen when you collect them all.
#  New: spinning coin animation, scrolling camera, win state.
#  CONTROLS: ARROWS / A-D = move   |   SPACE or UP = jump   |   R = restart
#
#  RUN IT:  python session_10.py
#  NEEDS:   the assets/ folder (python make_assets.py)
# ==================================================================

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
