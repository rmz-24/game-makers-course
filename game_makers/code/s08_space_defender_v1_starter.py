# ==================================================================
#  CATCH-UP STARTER  (s08_space_defender_v1.py)
#  The code is finished EXCEPT for the blanks:  ____
#  Replace every ____ with the right word, number or symbol.
#  Stuck? Hints:
#   Blank group 1: Getting hit costs a life.
#   Blank group 2: When are you dead?
#   Blank group 3: True or False?
#  Check yourself: run it. If it works, you did it!
# ==================================================================

# ==================================================================
#  GAME MAKERS  -  SESSION 8: Score, Lives, Game Over
#  New ideas: drawing text, lives, a game_over flag, restarting
#  CONTROLS: LEFT / RIGHT arrows, SPACE = shoot, R = restart
#  RUN IT:  python s08_space_defender_v1.py        *** GAME 1, v1 ***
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
WHITE = (255, 255, 255)

# To show words: make a font, then "render" the words into a picture.
font = pygame.font.SysFont("Arial", 30)
big_font = pygame.font.SysFont("Arial", 70)

player = pygame.Rect(WIDTH // 2 - 30, HEIGHT - 80, 60, 40)
player_speed = 6

lasers = []
laser_speed = 9

enemies = []
enemy_size = 40
enemy_speed = 3
spawn_timer = 0

score = 0
lives = 3
game_over = False

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and game_over == False:
                lasers.append(pygame.Rect(player.centerx - 3, player.top - 25, 6, 18))
            if event.key == pygame.K_r and game_over == True:
                # start over: put every variable back
                score = 0
                lives = 3
                lasers = []
                enemies = []
                game_over = False

    # Everything inside this "if" freezes when the game is over.
    if game_over == False:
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

        spawn_timer = spawn_timer + 1
        if spawn_timer > 40:
            spawn_timer = 0
            x = random.randint(0, WIDTH - enemy_size)
            enemies.append(pygame.Rect(x, -enemy_size, enemy_size, enemy_size))

        for enemy in enemies[:]:
            enemy.y = enemy.y + enemy_speed
            if enemy.top > HEIGHT:
                enemies.remove(enemy)

        # laser hits enemy
        for laser in lasers[:]:
            for enemy in enemies[:]:
                if laser.colliderect(enemy):
                    lasers.remove(laser)
                    enemies.remove(enemy)
                    score = score + 1
                    break

        # enemy hits player
        for enemy in enemies[:]:
            if enemy.colliderect(player):
                enemies.remove(enemy)
                lives = lives ____ 1
                if lives <= ____:
                    game_over = ____

    # ---- DRAW ----
    screen.fill(SPACE_BLUE)

    if game_over == False:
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

        score_text = font.render("Score: " + str(score), True, WHITE)
        screen.blit(score_text, (10, 10))
        lives_text = font.render("Lives: " + str(lives), True, WHITE)
        screen.blit(lives_text, (WIDTH - 140, 10))
    else:
        over_text = big_font.render("GAME OVER", True, RED)
        screen.blit(over_text, (WIDTH // 2 - over_text.get_width() // 2, 200))
        final_text = font.render("Final score: " + str(score), True, WHITE)
        screen.blit(final_text, (WIDTH // 2 - final_text.get_width() // 2, 300))
        again_text = font.render("Press R to play again", True, YELLOW)
        screen.blit(again_text, (WIDTH // 2 - again_text.get_width() // 2, 360))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
