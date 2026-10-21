# ==================================================================
#  CATCH-UP STARTER  (s08_enemies.py)
#  The code is finished EXCEPT for the blanks:  ____
#  Replace every ____ with the right word, number or symbol.
#  Stuck? Hints:
#   Blank group 1: Pick a number of frames. 60 frames = 1 second.
#   Blank group 2: The Rect command that asks: do these boxes overlap?
#   Blank group 3: A hit should make the score go...?
#  Check yourself: run it. If it works, you did it!
# ==================================================================

# ==================================================================
#  GAME MAKERS  -  SESSION 8: Enemies & Collisions
#  New ideas: random spawning, a timer counter, colliderect
#  CONTROLS: LEFT / RIGHT arrows, SPACE = shoot
#  RUN IT:  python s08_enemies.py     (your score shows in the console)
# ==================================================================

import pygame
import random

pygame.init()

WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Defender")
clock = pygame.time.Clock()

SPACE_BLUE = (10, 10, 40)
GREEN = (0, 255, 100)
YELLOW = (255, 255, 0)
RED = (255, 60, 60)

player = pygame.Rect(WIDTH // 2 - 30, HEIGHT - 80, 60, 40)
player_speed = 6

lasers = []
laser_speed = 9

enemies = []
enemy_size = 40
enemy_speed = 3
spawn_timer = 0          # counts frames
score = 0

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                lasers.append(pygame.Rect(player.centerx - 3, player.top - 25, 6, 18))

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player.x = player.x - player_speed
    if keys[pygame.K_RIGHT]:
        player.x = player.x + player_speed
    if player.left < 0:
        player.left = 0
    if player.right > WIDTH:
        player.right = WIDTH

    for laser in lasers[:]:
        laser.y = laser.y - laser_speed
        if laser.bottom < 0:
            lasers.remove(laser)

    # ---- SPAWN: one new enemy every 40 frames (a bit under 1 second) ----
    spawn_timer = spawn_timer + 1
    if spawn_timer > ____:
        spawn_timer = 0
        x = random.randint(0, WIDTH - enemy_size)
        enemies.append(pygame.Rect(x, -enemy_size, enemy_size, enemy_size))

    for enemy in enemies[:]:
        enemy.y = enemy.y + enemy_speed
        if enemy.top > HEIGHT:
            enemies.remove(enemy)

    # ---- COLLISION: does a laser box overlap an enemy box? ----
    for laser in lasers[:]:
        for enemy in enemies[:]:
            if laser.____(enemy):
                lasers.remove(laser)
                enemies.remove(enemy)
                score = score ____ 1
                print("Score:", score)
                break            # this laser is gone: stop checking it

    # ---- DRAW ----
    screen.fill(SPACE_BLUE)
    pygame.draw.rect(screen, GREEN, player)
    pygame.draw.polygon(screen, GREEN, [
        (player.left, player.top),
        (player.right, player.top),
        (player.centerx, player.top - 25),
    ])
    for laser in lasers:
        pygame.draw.rect(screen, YELLOW, laser)
    for enemy in enemies:
        pygame.draw.rect(screen, RED, enemy)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
