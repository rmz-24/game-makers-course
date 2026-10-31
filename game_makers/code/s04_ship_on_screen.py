# ==================================================================
#  GAME MAKERS  -  SESSION 4: Where Is Everything?
#  New ideas: coordinates (x, y), Rect, draw.rect / polygon / circle
#  RUN IT:  python s04_ship_on_screen.py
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
RED = (255, 60, 60)
YELLOW = (255, 255, 0)
WHITE = (255, 255, 255)

# x goes RIGHT, y goes DOWN. The top-left corner is (0, 0).
# A Rect is an invisible box:  Rect(x, y, width, height)
player = pygame.Rect(WIDTH // 2 - 30, HEIGHT - 80, 60, 40)
enemy = pygame.Rect(200, 120, 40, 40)
laser = pygame.Rect(player.centerx - 3, 350, 6, 18)

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(SPACE_BLUE)

    # a row of stars, made with a loop
    for i in range(8):
        pygame.draw.circle(screen, WHITE, (60 + i * 100, 50), 2)

    # the ship = a rectangle body + a triangle nose
    pygame.draw.rect(screen, GREEN, player)
    pygame.draw.polygon(screen, GREEN, [
        (player.left, player.top),
        (player.right, player.top),
        (player.centerx, player.top - 25),
    ])

    pygame.draw.rect(screen, RED, enemy)
    pygame.draw.rect(screen, YELLOW, laser)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
