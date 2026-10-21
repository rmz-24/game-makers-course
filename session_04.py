# ==================================================================
#  SPACE DEFENDER  -  SESSION 08/10
#  Collisions & Score: Hits and score
# ------------------------------------------------------------------
#  Lasers now destroy enemies and your score goes up.
#  CONTROLS: ARROWS = move   |   SPACE = shoot
#
#  RUN IT:  python session_08.py     (needs: pip install pygame)
# ==================================================================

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
