# ==================================================================
#  SPACE DEFENDER  -  SESSION 06/10
#  Real Art: images instead of rectangles
# ------------------------------------------------------------------
#  Your game had coloured boxes. Now it has REAL ART.
#  New: pygame.image.load, convert_alpha, blit, and a scrolling
#  two-layer background (parallax).
#  CONTROLS: ARROWS = move   |   SPACE = shoot   |   R = restart
#
#  RUN IT:  python session_06.py
#  NEEDS:   the assets/ folder next to this file
#           (make it with:  python make_assets.py)
# ==================================================================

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
