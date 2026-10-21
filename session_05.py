# ==================================================================
#  SPACE DEFENDER  -  SESSION 10/10
#  Polish & Show Off: SPACE DEFENDER — the final game
# ------------------------------------------------------------------
#  Sound, stars, and press R to restart. This is the whole game!
#  CONTROLS: ARROWS = move   |   SPACE = shoot   |   R = restart
#
#  RUN IT:  python session_10.py     (needs: pip install pygame)
# ==================================================================

import pygame
import random

pygame.init()
pygame.mixer.init()

WIDTH  = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Defender")
clock = pygame.time.Clock()

# Colors
SPACE_BLUE = (10, 10, 40)
GREEN      = (0, 255, 100)
YELLOW     = (255, 255, 0)
RED        = (255, 60, 60)
WHITE = (255, 255, 255)

font     = pygame.font.SysFont("Arial", 30)
big_font = pygame.font.SysFont("Arial", 70)

# ---- Optional sounds (game still works without files) ----
try:
    shoot_sound = pygame.mixer.Sound("shoot.wav")
except:
    shoot_sound = None
try:
    boom_sound = pygame.mixer.Sound("boom.wav")
except:
    boom_sound = None

# ---- Starry background (list of stars) ----
stars = []
for i in range(60):
    star_x = random.randint(0, WIDTH)
    star_y = random.randint(0, HEIGHT)
    stars.append([star_x, star_y])

# Player size (constant)
player_width  = 60
player_height = 40

# ---- A function that resets everything for a new game ----
def reset_game():
    global player_x, player_y, player_speed
    global lasers, laser_speed
    global enemies, enemy_size, enemy_speed, spawn_timer
    global score, lives, game_over

    player_x = WIDTH // 2 - player_width // 2
    player_y = HEIGHT - 80
    player_speed = 6

    lasers = []
    laser_speed = 8

    enemies = []
    enemy_size = 40
    enemy_speed = 3
    spawn_timer = 0

    score = 0
    lives = 3
    game_over = False

# Start the first game
reset_game()

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            # Shoot
            if event.key == pygame.K_SPACE and not game_over:
                lasers.append([player_x + player_width // 2, player_y - 25])
                if shoot_sound:
                    shoot_sound.play()
            # Restart after game over
            if event.key == pygame.K_r and game_over:
                reset_game()

    if not game_over:
        # Move stars down for a scrolling space feel
        for star in stars:
            star[1] = star[1] + 1
            if star[1] > HEIGHT:
                star[1] = 0
                star[0] = random.randint(0, WIDTH)

        # Movement
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player_x = player_x - player_speed
        if keys[pygame.K_RIGHT]:
            player_x = player_x + player_speed
        if player_x < 0:
            player_x = 0
        if player_x > WIDTH - player_width:
            player_x = WIDTH - player_width

        # Lasers
        for laser in lasers:
            laser[1] = laser[1] - laser_speed
        lasers = [laser for laser in lasers if laser[1] > 0]

        # Spawn enemies
        spawn_timer = spawn_timer + 1
        if spawn_timer > 40:
            spawn_timer = 0
            enemy_x = random.randint(0, WIDTH - enemy_size)
            enemies.append([enemy_x, -enemy_size])

        # Move enemies
        for enemy in enemies:
            enemy[1] = enemy[1] + enemy_speed
        enemies = [enemy for enemy in enemies if enemy[1] < HEIGHT]

        # Laser hits enemy
        for laser in lasers[:]:
            laser_rect = pygame.Rect(laser[0] - 3, laser[1], 6, 18)
            for enemy in enemies[:]:
                enemy_rect = pygame.Rect(enemy[0], enemy[1], enemy_size, enemy_size)
                if laser_rect.colliderect(enemy_rect):
                    if laser in lasers:
                        lasers.remove(laser)
                    if enemy in enemies:
                        enemies.remove(enemy)
                    score = score + 1
                    if boom_sound:
                        boom_sound.play()
                    break

        # Enemy hits player
        player_rect = pygame.Rect(player_x, player_y, player_width, player_height)
        for enemy in enemies[:]:
            enemy_rect = pygame.Rect(enemy[0], enemy[1], enemy_size, enemy_size)
            if player_rect.colliderect(enemy_rect):
                enemies.remove(enemy)
                lives = lives - 1
                if lives <= 0:
                    game_over = True

    # ---- DRAW ----
    screen.fill(SPACE_BLUE)

    # Stars
    for star in stars:
        pygame.draw.circle(screen, WHITE, (star[0], star[1]), 2)

    if not game_over:
        # Ship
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
