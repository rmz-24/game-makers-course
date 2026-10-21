# ==================================================================
#  CATCH-UP STARTER  (s11_space_defender_final.py)
#  The code is finished EXCEPT for the blanks:  ____
#  Replace every ____ with the right word, number or symbol.
#  Stuck? Hints:
#   Blank group 1: FAR layer = slow. Pick a small number.
#   Blank group 2: NEAR layer = faster than far.
#   Blank group 3: Smaller = slower explosion. Try 0.05 and 0.5.
#  Check yourself: run it. If it works, you did it!
# ==================================================================

# ==================================================================
#  GAME MAKERS  -  SESSION 11: Juice It Up
#  New ideas: parallax scrolling, explosions that delete themselves,
#             sound effects
#  CONTROLS: LEFT / RIGHT arrows, SPACE = shoot, R = restart
#  RUN IT:  python s11_space_defender_final.py     *** GAME 1 DONE ***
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


def load(name):
    path = os.path.join("assets", name)
    return pygame.image.load(path).convert_alpha()


# ---- SOUND (the game still works if there is no sound) ----
try:
    pygame.mixer.init()
    shoot_sound = pygame.mixer.Sound(os.path.join("assets", "shoot.wav"))
    boom_sound = pygame.mixer.Sound(os.path.join("assets", "boom.wav"))
except pygame.error:
    shoot_sound = None
    boom_sound = None


def play(sound):
    if sound is not None:
        sound.play()


ship_frames = [load("ship_%d.png" % i) for i in range(3)]
enemy_frames = [load("enemy_%d.png" % i) for i in range(4)]
boom_frames = [load("boom_%d.png" % i) for i in range(4)]
laser_img = load("laser.png")
stars_far = load("stars_0.png")
stars_near = load("stars_1.png")

player = ship_frames[0].get_rect(midbottom=(WIDTH // 2, HEIGHT - 10))
player_speed = 6
enemy_size = enemy_frames[0].get_width()

anim_timer = 0
anim_frame = 0
ANIM_SPEED = 6

# Parallax: the far layer is slow, the near layer is fast.
far_y = 0
near_y = 0

lasers = []
laser_speed = 9
enemies = []
enemy_speed = 3
spawn_timer = 0

# Each explosion is a little list: [x, y, which_picture]
booms = []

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
                play(shoot_sound)
            if event.key == pygame.K_r and game_over == True:
                score = 0
                lives = 3
                lasers = []
                enemies = []
                booms = []
                game_over = False

    if game_over == False:
        anim_timer = anim_timer + 1
        if anim_timer >= ANIM_SPEED:
            anim_timer = 0
            anim_frame = anim_frame + 1

        # % wraps the number back to 0 when it reaches HEIGHT
        far_y = (far_y + ____) % HEIGHT
        near_y = (near_y + ____) % HEIGHT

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
                    booms.append([enemy.x - 10, enemy.y - 10, 0])
                    score = score + 1
                    play(boom_sound)
                    break

        for enemy in enemies[:]:
            if enemy.colliderect(player):
                enemies.remove(enemy)
                booms.append([enemy.x - 10, enemy.y - 10, 0])
                play(boom_sound)
                lives = lives - 1
                if lives <= 0:
                    game_over = True

    # Explosions keep playing even after game over.
    # 0.25 per frame = each picture lasts 4 frames.
    for boom in booms[:]:
        boom[2] = boom[2] + ____
        if boom[2] >= len(boom_frames):
            booms.remove(boom)

    # ---- DRAW ----
    screen.fill(SPACE_BLUE)

    # Each layer is drawn TWICE, one above the other, so there is never a gap.
    screen.blit(stars_far, (0, far_y))
    screen.blit(stars_far, (0, far_y - HEIGHT))
    screen.blit(stars_near, (0, near_y))
    screen.blit(stars_near, (0, near_y - HEIGHT))

    if game_over == False:
        screen.blit(ship_frames[anim_frame % len(ship_frames)], player)
        for laser in lasers:
            screen.blit(laser_img, laser)
        enemy_pic = enemy_frames[anim_frame % len(enemy_frames)]
        for enemy in enemies:
            screen.blit(enemy_pic, enemy)

    # int() turns 2.75 into 2 so we can pick a picture
    for boom in booms:
        screen.blit(boom_frames[int(boom[2])], (boom[0], boom[1]))

    if game_over == False:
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
