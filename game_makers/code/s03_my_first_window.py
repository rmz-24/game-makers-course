# ==================================================================
#  GAME MAKERS  -  SESSION 3: Your First Window
#  New ideas: the game loop (CHECK, UPDATE, DRAW), colours
#  RUN IT:  python s03_my_first_window.py
# ==================================================================

import pygame

pygame.init()

WIDTH = 1000
HEIGHT = 1000
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My First Window")
clock = pygame.time.Clock()

# A colour is three numbers: (Red, Green, Blue), each 0 to 255.
SPACE_BLUE = (100, 100, 40)
ORANGE = (255, 160, 0)

running = True
while running:

    # 1. CHECK - did the player do something?
    for event in pygame.event.get():
        if event.type == pygame.QUIT:        # clicked the X
            running = False

    # 2. UPDATE - change the numbers
    mouse_pos = pygame.mouse.get_pos()       # where is the mouse?
    radius = 20
    if pygame.mouse.get_pressed()[0]:        # left button held down?
        radius = 40

    # 3. DRAW - paint the picture
    screen.fill((255, 90, 90)) 
    pygame.draw.circle(screen, ORANGE, mouse_pos, radius)

    pygame.display.flip()                    # show the picture
    clock.tick(60)                           # 60 times per second

pygame.quit()
