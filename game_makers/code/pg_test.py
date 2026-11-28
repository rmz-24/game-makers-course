# ==================================================================
#  CHEAT SHEET 2, BOX 3: A Rect is an invisible box
#  Press SPACE to show / hide the boxes.
#  RUN IT:  python pg_test.py
# ==================================================================

import pygame

pygame.init()
WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My first window")
clock = pygame.time.Clock()

GREEN = (80, 220, 120)
YELLOW = (255, 220, 0)
RED = (220, 50, 50)

# Make the Rects ONCE, above the game loop.
#                  x    y    width height
box = pygame.Rect(100, 100, 200, 120)

# In the middle: half the screen, minus half the box (60 // 2 = 30).
player = pygame.Rect(WIDTH // 2 - 30, HEIGHT - 80, 60, 40)

# A Rect only remembers numbers. Look in the Shell:
print("box:", box)          # Rect(100, 100, 200, 120)
print("player:", player)    # Rect(370, 520, 60, 40)

show = True

running = True
while running:

    # 1. CHECK
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            show = not show          # flip True <-> False

    # 2. UPDATE (nothing moves yet)

    # 3. DRAW
    screen.fill((10, 10, 40))

    if show:
        # No draw = no box on screen. The Rects are still there!
        pygame.draw.rect(screen, GREEN, box)
        pygame.draw.rect(screen, YELLOW, player)

    # Red dot = the top-left corner (x, y). This is where a Rect starts.
    pygame.draw.circle(screen, RED, (box.x, box.y), 6)
    pygame.draw.circle(screen, RED, (player.x, player.y), 6)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
