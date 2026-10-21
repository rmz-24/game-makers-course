# ==================================================================
#  CATCH-UP STARTER  (s07_pew_pew.py)
#  The code is finished EXCEPT for the blanks:  ____
#  Replace every ____ with the right word, number or symbol.
#  Stuck? Hints:
#   Blank group 1: The list command that ADDS to the end.
#   Blank group 2: Lasers fly UP. Is up bigger or smaller y?
#  Check yourself: run it. If it works, you did it!
# ==================================================================

# ==================================================================
#  GAME MAKERS  -  SESSION 7: Pew Pew!
#  New ideas: lists (append / remove), KEYDOWN, loop over a copy
#  CONTROLS: LEFT / RIGHT arrows, SPACE = shoot
#  RUN IT:  python s07_pew_pew.py
# ==================================================================

import pygame

pygame.init()

WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Defender")
clock = pygame.time.Clock()

SPACE_BLUE = (10, 10, 40)
GREEN = (0, 255, 100)
YELLOW = (255, 255, 0)

player = pygame.Rect(WIDTH // 2 - 30, HEIGHT - 80, 60, 40)
player_speed = 6

# A list holds MANY things. Ours starts empty: no lasers yet.
lasers = []
laser_speed = 9

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        # KEYDOWN = the key was just TAPPED (one event per press)
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                new_laser = pygame.Rect(player.centerx - 3, player.top - 25, 6, 18)
                lasers.____(new_laser)        # add it to the list

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player.x = player.x - player_speed
    if keys[pygame.K_RIGHT]:
        player.x = player.x + player_speed
    if player.left < 0:
        player.left = 0
    if player.right > WIDTH:
        player.right = WIDTH

    # Move every laser up. Remove the ones that left the screen.
    # We loop over a COPY (lasers[:]) so removing is safe.
    for laser in lasers[:]:
        laser.y = laser.y ____ laser_speed
        if laser.bottom < 0:
            lasers.remove(laser)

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

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
