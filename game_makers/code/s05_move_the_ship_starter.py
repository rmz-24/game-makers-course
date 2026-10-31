# ==================================================================
#  CATCH-UP STARTER  (s05_move_the_ship.py)
#  The code is finished EXCEPT for the blanks:  ____
#  Replace every ____ with the right word, number or symbol.
#  Stuck? Hints:
#   Blank group 1: Left means x gets SMALLER. Which key? Which sign?
#   Blank group 2: Right means x gets BIGGER.
#  Check yourself: run it. If it works, you did it!
# ==================================================================

# ==================================================================
#  GAME MAKERS  -  SESSION 5: Move the Ship
#  New ideas: variables as position, held keys, staying on screen
#  CONTROLS: LEFT / RIGHT arrows
#  RUN IT:  python s05_move_the_ship.py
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

player = pygame.Rect(WIDTH // 2 - 30, HEIGHT - 80, 60, 40)
player_speed = 6

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # ---- UPDATE ----
    # get_pressed() answers: "which keys are held down RIGHT NOW?"
    keys = pygame.key.get_pressed()
    if keys[pygame.K_____]:
        player.x = player.x ____ player_speed
    if keys[pygame.K_____]:
        player.x = player.x ____ player_speed

    # stay on the screen!
    if player.left < 0:
        player.left = 0
    if player.right > WIDTH:
        player.right = WIDTH

    # ---- DRAW ----
    screen.fill(SPACE_BLUE)
    pygame.draw.rect(screen, GREEN, player)
    pygame.draw.polygon(screen, GREEN, [
        (player.left, player.top),
        (player.right, player.top),
        (player.centerx, player.top - 25),
    ])

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
