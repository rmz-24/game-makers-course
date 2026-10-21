# ==================================================================
#  CATCH-UP STARTER  (s10_pictures_and_animation.py)
#  The code is finished EXCEPT for the blanks:  ____
#  Replace every ____ with the right word, number or symbol.
#  Stuck? Hints:
#   Blank group 1: The variable that holds the file's address.
#   Blank group 2: How many game frames per picture? Try 1, 6, 30.
#   Blank group 3: % needs the list's length.
#  Check yourself: run it. If it works, you did it!
# ==================================================================

# ==================================================================
#  GAME MAKERS  -  SESSION 10: Pictures & Animation
#  New ideas: loading images, blit, a function you write (load),
#             animation = a list of pictures + a timer
#  CONTROLS: LEFT / RIGHT arrows, SPACE = shoot, R = restart
#  RUN IT:  python s10_pictures_and_animation.py
#  NEEDS:   the assets folder (next to this file)
# ==================================================================

import pygame
import random
import os

pygame.init()

WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Defender")
clock = pygame.time.Clock()

SPACE_BLUE = (10, 10, 40)
RED = (255, 60, 60)
YELLOW = (255, 255, 0)
WHITE = (255, 255, 255)

font = pygame.font.SysFont("Arial", 30)
big_font = pygame.font.SysFont("Arial", 70)


# Our own command! Give it a file name, get back a picture.
# convert_alpha() keeps see-through parts see-through.
def load(name):
    path = os.path.join("assets", name)
    return pygame.image.load(____).convert_alpha()


# An animation is a LIST of pictures, like a flip-book.
ship_frames = [load("ship_0.png"), load("ship_1.png"), load("ship_2.png")]
enemy_frames = [load("enemy_0.png"), load("enemy_1.png"),
                load("enemy_2.png"), load("enemy_3.png")]
laser_img = load("laser.png")

# Ask the picture how big it is. Change the art and the code still works!
player = ship_frames[0].get_rect(midbottom=(WIDTH // 2, HEIGHT - 10))
player_speed = 6
enemy_size = enemy_frames[0].get_width()

# ONE timer drives every animation in the game.
anim_timer = 0
anim_frame = 0
ANIM_SPEED = ____            # change picture every 6 game frames

lasers = []
laser_speed = 9
enemies = []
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
                lasers.append(laser_img.get_rect(midbottom=(player.centerx, player.top + 20)))
            if event.key == pygame.K_r and game_over == True:
                score = 0
                lives = 3
                lasers = []
                enemies = []
                game_over = False

    if game_over == False:
        # advance the flip-book
        anim_timer = anim_timer + 1
        if anim_timer >= ANIM_SPEED:
            anim_timer = 0
            anim_frame = anim_frame + 1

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

        for laser in lasers[:]:
            for enemy in enemies[:]:
                if laser.colliderect(enemy):
                    lasers.remove(laser)
                    enemies.remove(enemy)
                    score = score + 1
                    break

        for enemy in enemies[:]:
            if enemy.colliderect(player):
                enemies.remove(enemy)
                lives = lives - 1
                if lives <= 0:
                    game_over = True

    # ---- DRAW ----
    screen.fill(SPACE_BLUE)

    if game_over == False:
        # % keeps the number inside the list:  0 1 2 0 1 2 0 1 2 ...
        ship_pic = ship_frames[anim_frame % len(____)]
        screen.blit(ship_pic, player)

        for laser in lasers:
            screen.blit(laser_img, laser)

        enemy_pic = enemy_frames[anim_frame % len(enemy_frames)]
        for enemy in enemies:
            screen.blit(enemy_pic, enemy)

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
