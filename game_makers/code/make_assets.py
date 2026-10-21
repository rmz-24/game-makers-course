"""
make_assets.py — generates all the PNG art for the course.

Run this ONCE to create the assets/ folder. Everything is drawn with pygame
itself, so there is nothing to download and no copyright to worry about.

    python make_assets.py
"""
import pygame, os, math

pygame.init()
OUT = "assets"
os.makedirs(OUT, exist_ok=True)

GREEN  = (0, 255, 100)
DARKG  = (0, 180, 70)
YELLOW = (255, 229, 60)
RED    = (255, 60, 60)
DARKR  = (180, 30, 40)
WHITE  = (255, 255, 255)
BLUE   = (80, 170, 255)
SKIN   = (255, 205, 150)
PURPLE = (170, 90, 220)


def save(surf, name):
    pygame.image.save(surf, os.path.join(OUT, name))
    print("  wrote", os.path.join(OUT, name))


# ---------------------------------------------------------------- ship
def make_ship(flame):
    """Player ship. flame=0/1/2 gives a 3-frame engine animation."""
    s = pygame.Surface((60, 78), pygame.SRCALPHA)
    # engine flame first (behind the hull)
    sizes = [(10, 12), (10, 20), (10, 16)]
    w, h = sizes[flame]
    cols = [YELLOW, (255, 140, 40), RED]
    pygame.draw.polygon(s, cols[flame], [
        (30 - w // 2, 62), (30 + w // 2, 62), (30, 62 + h)])
    # hull
    pygame.draw.polygon(s, GREEN, [(4, 46), (56, 46), (30, 8)])
    pygame.draw.rect(s, GREEN, (4, 46, 52, 18))
    pygame.draw.rect(s, DARKG, (4, 58, 52, 6))       # shading
    pygame.draw.circle(s, BLUE, (30, 40), 7)          # cockpit
    pygame.draw.circle(s, WHITE, (28, 38), 3)         # glint
    pygame.draw.polygon(s, DARKG, [(0, 64), (14, 46), (14, 64)])   # fins
    pygame.draw.polygon(s, DARKG, [(60, 64), (46, 46), (46, 64)])
    return s


for i in range(3):
    save(make_ship(i), f"ship_{i}.png")


# ---------------------------------------------------------------- enemy
def make_enemy(frame):
    """Wobbling alien. 4 frames = eye moves + legs wiggle."""
    s = pygame.Surface((44, 44), pygame.SRCALPHA)
    wob = [0, 1, 0, -1][frame]
    pygame.draw.circle(s, RED, (22, 20 + wob), 15)
    pygame.draw.circle(s, DARKR, (22, 26 + wob), 12)
    # eye looks left/right
    ex = 22 + [-3, 0, 3, 0][frame]
    pygame.draw.circle(s, WHITE, (ex, 18 + wob), 6)
    pygame.draw.circle(s, (20, 20, 30), (ex, 18 + wob), 3)
    # legs
    for lx in (8, 16, 28, 36):
        ly = 34 + wob + (2 if (lx // 8 + frame) % 2 else 0)
        pygame.draw.line(s, DARKR, (lx, 30 + wob), (lx - 2, ly + 6), 3)
    return s


for i in range(4):
    save(make_enemy(i), f"enemy_{i}.png")


# ---------------------------------------------------------------- laser
las = pygame.Surface((8, 24), pygame.SRCALPHA)
pygame.draw.rect(las, WHITE, (2, 0, 4, 24), border_radius=2)
pygame.draw.rect(las, YELLOW, (0, 2, 8, 20), border_radius=3)
save(las, "laser.png")


# ---------------------------------------------------------------- explosion
for i in range(4):
    s = pygame.Surface((64, 64), pygame.SRCALPHA)
    r = 8 + i * 8
    col = [WHITE, YELLOW, (255, 140, 40), (120, 40, 40)][i]
    pygame.draw.circle(s, col, (32, 32), r)
    for a in range(8):
        ang = a * math.pi / 4 + i * 0.2
        x = 32 + math.cos(ang) * (r + 6)
        y = 32 + math.sin(ang) * (r + 6)
        pygame.draw.circle(s, col, (int(x), int(y)), max(1, 5 - i))
    save(s, f"boom_{i}.png")


# ---------------------------------------------------------------- space bg
for layer, (n, rad, col) in enumerate([(70, 1, (90, 100, 160)),
                                       (35, 2, (150, 160, 210))]):
    import random
    random.seed(7 + layer)
    s = pygame.Surface((800, 600), pygame.SRCALPHA)
    for _ in range(n):
        x, y = random.randint(0, 799), random.randint(0, 599)
        pygame.draw.circle(s, col, (x, y), rad)
    save(s, f"stars_{layer}.png")


# ---------------------------------------------------------------- hero (platformer)
def make_hero(frame):
    """
    frame 0     = idle
    frames 1-4  = run cycle
    frame 5     = jump
    """
    s = pygame.Surface((36, 48), pygame.SRCALPHA)
    bob = [0, 0, -1, 0, 1, -2][frame]
    # legs
    if frame in (1, 3):
        pygame.draw.rect(s, (60, 70, 120), (10, 34, 6, 14))
        pygame.draw.rect(s, (60, 70, 120), (20, 34, 6, 14))
    elif frame == 2:
        pygame.draw.rect(s, (60, 70, 120), (6, 34, 6, 14))
        pygame.draw.rect(s, (60, 70, 120), (24, 34, 6, 12))
    elif frame == 4:
        pygame.draw.rect(s, (60, 70, 120), (24, 34, 6, 14))
        pygame.draw.rect(s, (60, 70, 120), (6, 34, 6, 12))
    elif frame == 5:
        pygame.draw.rect(s, (60, 70, 120), (8, 32, 6, 10))
        pygame.draw.rect(s, (60, 70, 120), (22, 36, 6, 10))
    else:
        pygame.draw.rect(s, (60, 70, 120), (12, 34, 5, 14))
        pygame.draw.rect(s, (60, 70, 120), (19, 34, 5, 14))
    # body + head
    pygame.draw.rect(s, PURPLE, (9, 16 + bob, 18, 20), border_radius=4)
    pygame.draw.circle(s, SKIN, (18, 11 + bob), 8)
    pygame.draw.circle(s, (40, 30, 60), (21, 10 + bob), 2)     # eye
    # arm
    if frame == 5:
        pygame.draw.rect(s, SKIN, (26, 12 + bob, 5, 12), border_radius=2)
    else:
        pygame.draw.rect(s, SKIN, (26, 20 + bob, 5, 10), border_radius=2)
    return s


for i in range(6):
    save(make_hero(i), f"hero_{i}.png")


# ---------------------------------------------------------------- tiles
grass = pygame.Surface((40, 40), pygame.SRCALPHA)
pygame.draw.rect(grass, (95, 70, 45), (0, 8, 40, 32))
pygame.draw.rect(grass, (70, 50, 32), (0, 8, 40, 32), 2)
pygame.draw.rect(grass, (70, 200, 90), (0, 0, 40, 10))
for x in range(0, 40, 8):
    pygame.draw.rect(grass, (50, 170, 70), (x, 8, 4, 4))
save(grass, "tile_grass.png")

dirt = pygame.Surface((40, 40), pygame.SRCALPHA)
pygame.draw.rect(dirt, (95, 70, 45), (0, 0, 40, 40))
pygame.draw.rect(dirt, (70, 50, 32), (0, 0, 40, 40), 2)
save(dirt, "tile_dirt.png")

coin_frames = 4
for i in range(coin_frames):
    s = pygame.Surface((24, 24), pygame.SRCALPHA)
    w = [10, 6, 2, 6][i]          # spin: wide -> thin -> wide
    pygame.draw.ellipse(s, (255, 200, 40), (12 - w, 2, w * 2, 20))
    if w > 4:
        pygame.draw.ellipse(s, (255, 235, 150), (12 - w + 2, 5, (w - 2) * 2, 14))
    save(s, f"coin_{i}.png")

# hills background for the platformer
hills = pygame.Surface((800, 600), pygame.SRCALPHA)
pygame.draw.rect(hills, (120, 190, 255), (0, 0, 800, 600))
for i, (cx, r, col) in enumerate([(120, 150, (90, 160, 220)),
                                  (380, 190, (70, 140, 200)),
                                  (650, 160, (90, 160, 220))]):
    pygame.draw.circle(hills, col, (cx, 600), r)
pygame.draw.circle(hills, (255, 240, 170), (690, 90), 40)   # sun
save(hills, "bg_hills.png")

clouds = pygame.Surface((800, 600), pygame.SRCALPHA)
for cx, cy, s_ in [(100, 90, 1.0), (330, 60, 0.7), (560, 110, 1.2), (740, 70, 0.8)]:
    for dx, dy, r in [(0, 0, 26), (22, 4, 20), (-22, 4, 18), (6, -12, 18)]:
        pygame.draw.circle(clouds, (255, 255, 255),
                           (int(cx + dx * s_), int(cy + dy * s_)), int(r * s_))
save(clouds, "clouds.png")

# ---------------------------------------------------------------- sounds
import wave, struct, random


def save_wav(name, samples):
    path = os.path.join(OUT, name)
    with wave.open(path, "w") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(22050)
        w.writeframes(b"".join(struct.pack("<h", int(v)) for v in samples))
    print("  wrote", path)


# shoot.wav: a short "pew" - a square wave whose pitch drops quickly
pew = []
for n in range(int(22050 * 0.18)):
    t = n / 22050
    freq = 900 - 3500 * t
    value = 1 if math.sin(2 * math.pi * freq * t) > 0 else -1
    pew.append(value * 6000 * (1 - t / 0.18))
save_wav("shoot.wav", pew)

# boom.wav: noise that fades out
random.seed(1)
boom = []
for n in range(int(22050 * 0.35)):
    t = n / 22050
    boom.append(random.uniform(-1, 1) * 9000 * (1 - t / 0.35))
save_wav("boom.wav", boom)

print("\nAll art written to the 'assets' folder. You can open the PNGs and")
print("repaint them however you like — the code will still load them.")
pygame.quit()
