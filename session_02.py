# ==================================================================
#  SPACE DEFENDER  -  SESSION 04/10
#  Our Hero Appears: The ship on screen
# ------------------------------------------------------------------
#  Your spaceship is drawn near the bottom. It can't move yet!
#
#  RUN IT:  python session_04.py     (needs: pip install pygame)
# ==================================================================

import pygame

pygame.init()

WIDTH  = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Defender")
clock = pygame.time.Clock()

# Colors
SPACE_BLUE = (10, 10, 40)
GREEN      = (0, 255, 100)

# ---- PLAYER (the spaceship) ----
player_width  = 60
player_height = 40
player_x = WIDTH // 2 - player_width // 2   # centered
player_y = HEIGHT - 80                       # near the bottom

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Draw
    screen.fill(SPACE_BLUE)

    # Draw the spaceship as a green rectangle
    pygame.draw.rect(screen, GREEN, (player_x, player_y, player_width, player_height))
    # A little "nose" triangle on top of the ship
    pygame.draw.polygon(screen, GREEN, [
        (player_x, player_y),
        (player_x + player_width, player_y),
        (player_x + player_width // 2, player_y - 25)
    ])

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
