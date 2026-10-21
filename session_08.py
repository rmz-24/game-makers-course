# ==================================================================
#  COIN QUEST  -  SESSION 08/10
#  A new game: gravity and jumping
# ------------------------------------------------------------------
#  A brand new game! Space Defender is finished — now we build a
#  PLATFORMER, and the big new idea is GRAVITY.
#  New: velocity, gravity, jumping, landing on ground.
#  CONTROLS: ARROWS / A-D = move   |   SPACE or UP = jump
#
#  RUN IT:  python session_08.py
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
