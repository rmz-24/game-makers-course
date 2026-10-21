# ==================================================================
#  SPACE DEFENDER  -  SESSION 07/10
#  Animation: bringing the art to life
# ------------------------------------------------------------------
#  Still pictures are boring. Now the engine flickers, the aliens
#  wobble, and enemies EXPLODE.
#  New: frame lists, an animation timer, and explosions that
#  delete themselves when finished.
#  CONTROLS: ARROWS = move   |   SPACE = shoot   |   R = restart
#
#  RUN IT:  python session_07.py
#  NEEDS:   the assets/ folder (python make_assets.py)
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
