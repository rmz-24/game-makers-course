# ==================================================================
#  COIN QUEST  -  SESSION 09/10
#  Platforms, tiles and a run cycle
# ------------------------------------------------------------------
#  A flat floor is boring. Now we build a LEVEL out of a map, land
#  on platforms, and the hero runs, turns and jumps properly.
#  New: tile maps, per-axis collision, sprite flipping, animation.
#  CONTROLS: ARROWS / A-D = move   |   SPACE or UP = jump
#
#  RUN IT:  python session_09.py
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
