# ==================================================================
#  SPACE DEFENDER  -  SESSION 06/10
#  Pew Pew! Shooting: Lasers away
# ------------------------------------------------------------------
#  Press SPACE to shoot. Hold LEFT/RIGHT to fly.
#  CONTROLS: ARROWS = move   |   SPACE = shoot
#
#  RUN IT:  python session_06.py     (needs: pip install pygame)
# ==================================================================

import pygame

pygame.init()

WIDTH  = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Defender")
clock = pygame.time.Clock()

SPACE_BLUE = (10, 10, 40)
GREEN      = (0, 255, 100)
YELLOW = (255, 255, 0)

# Player
player_width  = 60
player_height = 40
player_x = WIDTH // 2 - player_width // 2
player_y = HEIGHT - 80
player_speed = 6

# Lasers — a list of [x, y] positions
lasers = []
laser_speed = 8

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        # Shoot when SPACE is pressed
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                laser_x = player_x + player_width // 2
                laser_y = player_y - 25
                lasers.append([laser_x, laser_y])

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

    # Move lasers up
    for laser in lasers:
        laser[1] = laser[1] - laser_speed

    # Remove lasers that went off the top
    lasers = [laser for laser in lasers if laser[1] > 0]

    # ---- DRAW ----
    screen.fill(SPACE_BLUE)

    # Ship
    pygame.draw.rect(screen, GREEN, (player_x, player_y, player_width, player_height))
    pygame.draw.polygon(screen, GREEN, [
        (player_x, player_y),
        (player_x + player_width, player_y),
        (player_x + player_width // 2, player_y - 25)
    ])

    # Lasers
    for laser in lasers:
        pygame.draw.rect(screen, YELLOW, (laser[0] - 3, laser[1], 6, 18))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
