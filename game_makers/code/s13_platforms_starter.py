# ==================================================================
#  CATCH-UP STARTER  (s13_platforms.py)
#  The code is finished EXCEPT for the blanks:  ____
#  Replace every ____ with the right word, number or symbol.
#  Stuck? Hints:
#   Blank group 1: Going right, we hit the block's ??? side.
#   Blank group 2: Flip sideways = flip horizontally.
#   Blank group 3: Land ON TOP of the block.
#  Check yourself: run it. If it works, you did it!
# ==================================================================

# ==================================================================
#  GAME MAKERS  -  SESSION 13: Platforms & the Golden Rule
#  New ideas: levels drawn with letters, one-axis-at-a-time
#             collision, flipping a picture, a run cycle
#  CONTROLS: LEFT / RIGHT arrows (or A / D), SPACE or UP = jump
#  RUN IT:  python s13_platforms.py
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


def load(name):
    path = os.path.join("assets", name)
    return pygame.image.load(path).convert_alpha()


hero_frames = [load("hero_%d.png" % i) for i in range(6)]
bg_hills = load("bg_hills.png")
grass_img = load("tile_grass.png")
dirt_img = load("tile_dirt.png")

TILE = 40

# ---- THE LEVEL: draw it with letters! ----------------------------
#   G = grass block     D = dirt block     . = empty air
# Change a dot to a G and a platform appears. Try it!
LEVEL = [
    "....................",
    "....................",
    "....................",
    "....................",
    "....................",
    "....................",
    "....................",
    "....................",
    "...............GGGG.",
    ".GGG................",
    "..........GGGG......",
    "....................",
    ".....GGG............",
    "....................",
    "GGGGGGGGGGGGGGGGGGGG",
    "DDDDDDDDDDDDDDDDDDDD",
]

# Turn the letters into rectangles ONCE, before the game starts.
solids = []
tiles_to_draw = []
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

hero = hero_frames[0].get_rect(topleft=(80, 100))
hero_speed = 5
hero_vy = 0
GRAVITY = 1
JUMP_POWER = -16
MAX_FALL = 20             # terminal velocity: never fall faster than this
on_ground = False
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

    keys = pygame.key.get_pressed()
    move_x = 0
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        move_x = -hero_speed
        facing_right = False
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        move_x = hero_speed
        facing_right = True

    # ============================================================
    #  THE GOLDEN RULE: ONE DIRECTION AT A TIME.
    #  Move sideways, fix sideways.  THEN move up/down, fix up/down.
    # ============================================================

    # 1) sideways
    hero.x = hero.x + move_x
    for block in solids:
        if hero.colliderect(block):
            if move_x > 0:                  # we were going right
                hero.right = block.____     # stop at its ____ edge
            elif move_x < 0:                # we were going left
                hero.left = block.right

    # 2) up and down
    hero_vy = hero_vy + GRAVITY
    if hero_vy > MAX_FALL:
        hero_vy = MAX_FALL
    hero.y = hero.y + hero_vy
    on_ground = False
    for block in solids:
        if hero.colliderect(block):
            if hero_vy > 0:                 # falling: land on top
                hero.bottom = block.____
                on_ground = ____
            elif hero_vy < 0:               # rising: bonk your head
                hero.top = block.bottom
            hero_vy = 0

    if hero.left < 0:
        hero.left = 0
    if hero.right > WIDTH:
        hero.right = WIDTH
    if hero.top > HEIGHT + 200:             # fell out of the world
        hero.topleft = (80, 100)
        hero_vy = 0

    # ---- animation ----
    anim_timer = anim_timer + 1
    if anim_timer >= 5:
        anim_timer = 0
        anim_frame = anim_frame + 1

    # ---- the right picture for the right moment ----
    if on_ground == False:
        pic = hero_frames[5]                         # jumping
    elif move_x != 0:
        pic = hero_frames[1 + anim_frame % 4]        # running: 1,2,3,4
    else:
        pic = hero_frames[0]                         # standing
    if facing_right == False:
        pic = pygame.transform.flip(pic, ____, False)   # mirror it

    # ---- DRAW ----
    screen.blit(bg_hills, (0, 0))
    for img, x, y in tiles_to_draw:
        screen.blit(img, (x, y))
    screen.blit(pic, hero)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
