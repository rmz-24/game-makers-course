# ==================================================================
#  CATCH-UP STARTER  (s11_gravity.py)
#  The code is finished EXCEPT for the blanks:  ____
#  Replace every ____ with the right word, number or symbol.
#  Stuck? Hints:
#   Blank group 1: Try 1. Then try 0 and 3 on purpose.
#   Blank group 2: Negative = UP. How hard is the shove?
#   Blank group 3: Each frame we fall a bit FASTER.
#   Blank group 4: Move by the speed.
#  Check yourself: run it. If it works, you did it!
# ==================================================================

# ==================================================================
#  GAME MAKERS  -  SESSION 11: Gravity & Jumping       (GAME 2: COIN QUEST)
#  New ideas: velocity, gravity (2 lines!), jumping, on_ground
#  CONTROLS: LEFT / RIGHT arrows (or A / D), SPACE or UP = jump
#  RUN IT:  python s11_gravity.py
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


# hero_0 = standing, hero_1..4 = running, hero_5 = jumping
hero_frames = [load("hero_%d.png" % i) for i in range(6)]
bg_hills = load("bg_hills.png")
grass_img = load("tile_grass.png")
dirt_img = load("tile_dirt.png")

GROUND_Y = 520                 # where the grass starts
hero = hero_frames[0].get_rect(midbottom=(200, GROUND_Y))
hero_speed = 5

# VELOCITY = how fast you are moving up/down RIGHT NOW.
# Remember: DOWN is positive, so UP is negative!
hero_vy = 0
GRAVITY = ____            # try 0.2 (moon)... then 3 (anvil). Ints are best!
JUMP_POWER = ____
on_ground = False

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_SPACE, pygame.K_UP) and on_ground:
                hero_vy = JUMP_POWER           # one big shove UP

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        hero.x = hero.x - hero_speed
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        hero.x = hero.x + hero_speed
    if hero.left < 0:
        hero.left = 0
    if hero.right > WIDTH:
        hero.right = WIDTH

    # ---- GRAVITY: the whole trick is these two lines ----
    hero_vy = hero_vy ____ GRAVITY       # 1) fall a little faster than last frame
    hero.y = hero.y ____ hero_vy         # 2) move by that speed

    # ---- THE GROUND ----
    on_ground = False
    if hero.bottom >= GROUND_Y:
        hero.bottom = GROUND_Y        # feet exactly on the grass
        hero_vy = 0                   # stop falling
        on_ground = True

    # ---- DRAW ----
    screen.blit(bg_hills, (0, 0))
    for x in range(0, WIDTH, 40):
        screen.blit(grass_img, (x, GROUND_Y))
        screen.blit(dirt_img, (x, GROUND_Y + 40))
        screen.blit(dirt_img, (x, GROUND_Y + 80))

    if on_ground:
        pic = hero_frames[0]
    else:
        pic = hero_frames[5]          # jumping picture
    screen.blit(pic, hero)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
