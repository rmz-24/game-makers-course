# ==================================================================
#  GAME MAKERS  -  BONUS: Coin Quest, the 5-level version
#  Same game as s13_coin_quest.py, plus:
#     * 5 levels (collect every coin to open the next one)
#     * new tiles:  S = spring (super jump)   ^ = spikes (ouch!)
#     * LEVEL 5: a BOSS FIGHT against KING COIN.
#       Jump on his head 5 times. When he breaks, coins EVERYWHERE!
#     * LEVEL 6: a PARKOUR CHASE. MOH runs after you with a sword and
#       spits disgusting green goo. Reach the arena, then jump on his head!
#     * a MENU at the start: pick any level (keys or mouse)
#  CONTROLS: LEFT / RIGHT arrows (or A / D), SPACE or UP = jump (press again in the air = DOUBLE JUMP),
#            R = restart the level, ESC = back to the menu
#  MENU:     LEFT / RIGHT or 1-6 to choose, ENTER to play (or click)
#  RUN IT:  python s13_coin_quest_levels.py
#  NEEDS:   the assets folder (next to this file)
# ==================================================================

import pygame
import os
import math
import random

pygame.init()

WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Coin Quest - 5 Levels")
clock = pygame.time.Clock()

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 210, 60)
GOLD = (255, 200, 40)
DARK_GOLD = (200, 140, 20)
LIGHT_GOLD = (255, 235, 150)
RED = (230, 50, 60)
DARK = (30, 30, 50)
GREY = (170, 170, 185)
font = pygame.font.SysFont("Arial", 28)
small_font = pygame.font.SysFont("Arial", 20, bold=True)
big_font = pygame.font.SysFont("Arial", 64, bold=True)


def load(name):
    path = os.path.join("assets", name)
    return pygame.image.load(path).convert_alpha()


hero_frames = [load("hero_%d.png" % i) for i in range(6)]
coin_frames = [load("coin_%d.png" % i) for i in range(4)]
boom_frames = [load("boom_%d.png" % i) for i in range(4)]
bg_hills = load("bg_hills.png")
clouds_img = load("clouds.png")
grass_img = load("tile_grass.png")
dirt_img = load("tile_dirt.png")
boss2_face = load("boss2_face.png")
moh_head = pygame.transform.smoothscale(boss2_face, (56, 56))
moh_head_flip = pygame.transform.flip(moh_head, True, False)

TILE = 40

# ------------------------------------------------------------------
#  THE LEVELS.  One list of strings per level.
#    G = grass   D = dirt   c = coin   . = air   P = player start
#    S = spring  ^ = spikes   B = the boss (levels 5 and 6)
#  Every coin can be reached. (A program checked every jump!)
# ------------------------------------------------------------------
LEVELS = [
    {
        "name": "Level 1: Green Hills",
        "map": [
            "........................................",
            "........................................",
            "........................................",
            "........................................",
            "........................................",
            "........................................",
            "........................................",
            "................cc....................c.",
            "...............GGGG..................GGG",
            "..........cc..........c..........c......",
            ".........GGGG........GGG........GGGG....",
            ".....c......................c...........",
            "....GGG.................c..GGGG.........",
            "..P..........c......c...................",
            "GGGGGGGGGGGGGGGGGGGGGGGG..GGGGGGGGGGGGGG",
            "DDDDDDDDDDDDDDDDDDDDDDDD..DDDDDDDDDDDDDD",
        ],
    },
    {
        "name": "Level 2: Mind the Gaps",
        "map": [
            "................................................",
            "................................................",
            "................................................",
            "................................................",
            "................................................",
            "................................................",
            "................................................",
            "...............................ccc..............",
            "..............................GGGGG.............",
            "...........................c.................cc.",
            "...........cc.............GGG..........c....GGGG",
            "....c.....GGGG........cc..............GGG.......",
            "...GGG...............GGGG.......................",
            "..P.....c......c..c.................c.....c.....",
            "GGGGGGG...GGGG...GGGG....GGGGGGGGGG..GGGG...GGGG",
            "DDDDDDD...DDDD...DDDD....DDDDDDDDDD..DDDD...DDDD",
        ],
    },
    {
        "name": "Level 3: Spring Valley",
        "map": [
            "....................................................",
            "....................................................",
            "....................................................",
            "....................................................",
            "................................................ccc.",
            "...................cc.........cc................GGGG",
            "..................GGG.........GG....................",
            "............................................c.......",
            "....c...........c.........GG......GG.......GGG......",
            "...GGG.......GGGGG..................................",
            "...........................c...c........c...........",
            "....................................................",
            "......................c.............................",
            "..P...c...S...........S.....S....S......S.....S.....",
            "GGGGGGGGGGGGGGGG..GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG",
            "DDDDDDDDDDDDDDDD..DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD",
        ],
    },
    {
        "name": "Level 4: Spike Castle",
        "map": [
            "....................................................",
            "....................................................",
            "....................................................",
            "....................................................",
            "...............................c..................cc",
            "..............................GGG................GGG",
            "....................................................",
            "................c..........c...................c....",
            "...............GGG........GGG.................GGG...",
            "....................................................",
            "...........cc..........c..................c.........",
            "...........GG.........GGG................GGG........",
            "........c......c..................c.................",
            "..P....^^.c..^^.c....^^^^^^..c.^^^.c.^^^^^^^...c..",
            "GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG",
            "DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD",
        ],
    },
    {
        "name": "Level 5: KING COIN!",
        "boss": True,
        "tip": "Jump on his head!",
        "win_text": "King Coin is beaten!",
        "map": [
            "....................",
            "....................",
            "....................",
            "....................",
            "....................",
            "....................",
            "....................",
            "....................",
            "....GGG......GGG....",
            "....................",
            "....................",
            "GG................GG",
            "....................",
            "..P...........B.....",
            "GGGGGGGGGGGGGGGGGGGG",
            "DDDDDDDDDDDDDDDDDDDD",
        ],
    },
    {
        "name": "Level 6: Run from Moh!",
        "boss": True,
        "chaser": True,
        "boss_name": "MOH",
        "arena": 88,
        "tip": "RUN! Reach the flag, then jump on his head!",
        "win_text": "Moh is beaten!",
        "map": [
            "..............................................................................................................",
            "..............................................................................................................",
            "......................................................c.......................................................",
            "......................................................GG.................c....................................",
            "..............................................................................................................",
            "........................................................................GGG...................................",
            "....................................................c..............c........c.................................",
            "..................................................GG.....c...^.......................................c........",
            ".........................c.................................GGGGG...............GG...................GGG.......",
            "...........................GG.c.......c....c....c..................c.............c............................",
            "....................c............^............GG......................S........................c..............",
            "......................GG.......GGGGG.................................GGG...........GG.c.......GGG.............",
            "..............c...........................GGG...............................................c.................",
            ".B......P.......GGG................................................................................^^.........",
            "GGGGGGGGGGGGG...........................................................................GGGGGGGGGGGGGGGGGGGGGG",
            "DDDDDDDDDDDDD...........................................................................DDDDDDDDDDDDDDDDDDDDDD",
        ],
    },
]

GRAVITY = 1
JUMP_POWER = -16
SPRING_POWER = -23
MAX_FALL = 20
CB_W = 44              # Moh's body (the chase boss)
CB_H = 92
HERO_SPEED = 5
MAX_AIR_JUMPS = 1      # 1 = double jump, 2 = triple jump...


def build_level(level_map):
    """Turn a list of strings into rectangles we can use."""
    solids = []
    tiles = []
    coins = []
    springs = []
    spikes = []
    start = (100, 560)
    boss_start = (600, 560)
    for row_number, row in enumerate(level_map):
        for col_number, letter in enumerate(row):
            x = col_number * TILE
            y = row_number * TILE
            if letter == "G":
                solids.append(pygame.Rect(x, y, TILE, TILE))
                tiles.append((grass_img, x, y))
            elif letter == "D":
                solids.append(pygame.Rect(x, y, TILE, TILE))
                tiles.append((dirt_img, x, y))
            elif letter == "c":
                coins.append(pygame.Rect(x + 8, y + 8, 24, 24))
            elif letter == "S":
                springs.append(pygame.Rect(x + 4, y + 24, 32, 16))
            elif letter == "^":
                spikes.append(pygame.Rect(x + 6, y + 22, 28, 18))
            elif letter == "P":
                start = (x + TILE // 2, y + TILE)
            elif letter == "B":
                boss_start = (x + TILE // 2, y + TILE)
    return solids, tiles, coins, springs, spikes, start, boss_start


# ---------------------------- drawing helpers ----------------------------
def draw_spring(x, y, squashed):
    top = y + (10 if squashed else 0)
    pygame.draw.rect(screen, GREY, (x, y + 12, 32, 4))                     # base
    for i in range(3):                                                     # coil
        yy = top + 4 + i * (8 - (3 if squashed else 0))
        pygame.draw.line(screen, (90, 90, 110), (x + 6, yy), (x + 26, yy + 3), 3)
    pygame.draw.rect(screen, RED, (x - 2, top, 36, 6), border_radius=3)    # pad


def draw_spikes(x, y):
    for i in range(3):
        left = x + i * 10 - 1
        pygame.draw.polygon(screen, GREY, [(left, y + 18), (left + 10, y + 18), (left + 5, y)])
        pygame.draw.line(screen, WHITE, (left + 5, y + 1), (left + 3, y + 14), 1)


def draw_heart(x, y, full):
    color = RED if full else (90, 60, 70)
    pygame.draw.circle(screen, color, (x + 7, y + 7), 7)
    pygame.draw.circle(screen, color, (x + 19, y + 7), 7)
    pygame.draw.polygon(screen, color, [(x + 1, y + 10), (x + 25, y + 10), (x + 13, y + 24)])


def draw_boss(cx, bottom, w, h, look_x, flash, angry):
    """KING COIN: a big angry coin with a crown. Drawn with shapes, no PNG!"""
    body = pygame.Rect(0, 0, max(4, int(w)), int(h))
    body.midbottom = (int(cx), int(bottom))
    if flash:
        pygame.draw.ellipse(screen, WHITE, body)
    else:
        pygame.draw.ellipse(screen, DARK_GOLD, body)
        pygame.draw.ellipse(screen, GOLD, body.inflate(-10 * w / 88, -10))
        pygame.draw.ellipse(screen, LIGHT_GOLD, body.inflate(-34 * w / 88, -34), 4)
    # crown
    cw = body.width * 0.6
    left = cx - cw / 2
    top = body.top + 6
    crown = [(left, top), (left, top - 22), (left + cw * 0.25, top - 10),
             (left + cw * 0.5, top - 28), (left + cw * 0.75, top - 10),
             (left + cw, top - 22), (left + cw, top)]
    pygame.draw.polygon(screen, WHITE if flash else (255, 180, 0), crown)
    pygame.draw.polygon(screen, DARK_GOLD, crown, 2)
    if flash or w < 40:          # side-on while spinning: no face
        return
    # face (the eyes follow the hero!)
    s = w / 88
    for side in (-1, 1):
        ex = cx + side * 16 * s
        ey = body.centery - 8
        pygame.draw.ellipse(screen, WHITE, (ex - 9 * s, ey - 11, 18 * s, 22))
        pygame.draw.circle(screen, BLACK, (int(ex + look_x * 4 * s), int(ey + 2)), max(2, int(5 * s)))
        # angry eyebrows
        pygame.draw.line(screen, (120, 60, 0), (ex - side * 12 * s, ey - 18),
                         (ex + side * 8 * s, ey - 10), 4)
    if angry:
        pygame.draw.circle(screen, (255, 120, 90), (int(cx - 30 * s), body.centery + 12), 6)
        pygame.draw.circle(screen, (255, 120, 90), (int(cx + 30 * s), body.centery + 12), 6)
    mouth = pygame.Rect(0, 0, 30 * s, 16)
    mouth.center = (int(cx), body.centery + 22)
    pygame.draw.arc(screen, (120, 60, 0), mouth, 0.3, math.pi - 0.3, 4)   # a frown


# ---------------------------- particles ----------------------------
particles = []      # sparkles and dust: little dots that fly and fade
popups = []         # "+1" texts that float up
booms = []          # explosion animations
rings = []          # shockwave circles that grow and fade


def sparkle(x, y, amount, colors=(YELLOW, WHITE, LIGHT_GOLD), speed=4):
    for i in range(amount):
        angle = random.uniform(0, math.pi * 2)
        power = random.uniform(1, speed)
        life = random.randint(20, 40)
        particles.append({"x": x, "y": y,
                          "vx": math.cos(angle) * power, "vy": math.sin(angle) * power,
                          "life": life, "max": life,
                          "color": random.choice(colors), "size": random.randint(2, 5)})


# ---------------------------- game state ----------------------------
level_number = 0
total_score = 0
state = "play"           # "play", "complete" (next level soon) or "won"
state_timer = 0
tick = 0                 # counts every frame, for animations
shake = 0                # screen shake strength
white_flash = 0          # full-screen flash after the boss explodes


def new_loose_coin(x, y, vx, vy):
    """A coin that flies, falls and bounces (the boss drops these)."""
    return {"x": x, "y": y, "vx": vx, "vy": vy, "spin": random.randint(0, 3), "age": 0}


# Everything below is (re)set by start_level()
def start_level():
    global solids, tiles_to_draw, coins, springs, spikes, start_pos, LEVEL_WIDTH
    global level_coins_total, level_start_score, hero, hero_vy, push_x, on_ground, air_jumps
    global hearts, invincible, intro_timer, spring_squash, loose_coins
    global boss, boss_x, boss_y, boss_vx, boss_vy, boss_dir, boss_hp, boss_on_ground
    global boss_jump_timer, boss_hurt, boss_state, boss_timer, boss_squash, shockwaves
    global is_boss_level, camera_x, state
    global is_chaser, cb, goo, trail, safe_pos, safe_timer, arena_x, boss_max_hp
    level = LEVELS[level_number]
    level_map = level["map"]
    solids, tiles_to_draw, all_coins, springs, spikes, start_pos, boss_start = build_level(level_map)
    LEVEL_WIDTH = len(level_map[0]) * TILE
    coins = all_coins[:]
    level_coins_total = len(all_coins)
    level_start_score = total_score
    hero = hero_frames[0].get_rect(midbottom=start_pos)
    hero_vy = 0
    push_x = 0
    on_ground = False
    air_jumps = MAX_AIR_JUMPS
    hearts = 3
    invincible = 0
    intro_timer = 150
    spring_squash = {}
    loose_coins = []
    shockwaves = []
    camera_x = 0
    state = "play"
    particles.clear()
    popups.clear()
    booms.clear()
    rings.clear()
    is_boss_level = level.get("boss", False)
    boss_x = boss_start[0]          # the boss's centre-x
    boss_y = boss_start[1]          # the boss's bottom
    boss_vx = 0
    boss_vy = 0
    boss_dir = -1
    boss_hp = 5
    boss_on_ground = True
    boss_jump_timer = 120
    boss_hurt = 0
    boss_state = "alive" if is_boss_level else "none"   # alive, dying, exploded
    boss_timer = 0
    boss_squash = 0
    boss = pygame.Rect(0, 0, 88, 88)
    is_chaser = level.get("chaser", False)
    boss_max_hp = 5
    arena_x = level.get("arena", 0) * TILE
    goo = []                         # the disgusting stuff Moh spits
    trail = [start_pos]              # safe spots the hero stood on (Moh comes back from here)
    safe_pos = start_pos
    safe_timer = 0
    cb = {"x": boss_start[0], "y": boss_start[1], "vx": 0, "vy": 0, "ground": True,
          "face": 1, "act": "run", "t": 0, "hit": False, "stun": 0,
          "slash_cd": 60, "spit_cd": 200, "jump_cd": 0, "tele_cd": 0}
    if is_chaser:
        boss_max_hp = 4
        boss_hp = boss_max_hp
        boss = pygame.Rect(0, 0, CB_W, CB_H)


def respawn():
    global hero_vy, push_x
    hero.midbottom = start_pos
    hero_vy = 0
    push_x = 0
    sparkle(hero.centerx, hero.centery, 15, colors=(WHITE, (180, 220, 255)))


def hurt_hero(from_x):
    global hearts, invincible, push_x, hero_vy
    hearts = hearts - 1
    invincible = 90
    push_x = 12 if hero.centerx > from_x else -12
    hero_vy = -9


def hero_fell():
    """Chase level: a fall costs a heart and puts you back on the last safe spot."""
    global hearts, invincible, hero_vy, push_x
    hearts = hearts - 1
    invincible = 90
    hero.midbottom = safe_pos
    hero_vy = 0
    push_x = 0
    sparkle(hero.centerx, hero.centery, 15, colors=(WHITE, (180, 220, 255)))


# ---------------------------- MOH, the chase boss ----------------------------
GOO_COLORS = ((110, 200, 40), (160, 225, 60), (80, 140, 30), (200, 230, 90))


def goo_splat(x, y, amount=14):
    sparkle(x, y, amount, colors=GOO_COLORS, speed=4)


def shoot_goo():
    """Spit a blob that flies in an arc towards the hero (3 blobs when Moh is angry)."""
    c = cb
    ox = c["x"] + c["face"] * 12
    oy = c["y"] - 62
    count = 1 if boss_hp > 2 else 3
    flight = max(14, min(70, abs(hero.centerx - ox) / 7))      # frames in the air
    for k in range(count):
        vx = (hero.centerx - ox) / flight + random.uniform(-0.4, 0.4)
        vy = (hero.centery - oy - 0.5 * 0.3 * flight * flight) / flight
        vy = vy + (k - (count - 1) / 2) * 2.5
        goo.append({"x": ox, "y": oy, "vx": vx, "vy": vy, "r": random.randint(10, 13), "life": 240})
    goo_splat(ox, oy, 12)


def update_goo():
    for b in goo[:]:
        b["vy"] = b["vy"] + 0.3
        b["x"] = b["x"] + b["vx"]
        b["y"] = b["y"] + b["vy"]
        b["life"] = b["life"] - 1
        if tick % 2 == 0:                                   # drips
            particles.append({"x": b["x"], "y": b["y"], "vx": random.uniform(-0.3, 0.3), "vy": 0.5,
                              "life": 18, "max": 18, "color": random.choice(GOO_COLORS), "size": 3})
        rect = pygame.Rect(int(b["x"] - b["r"]), int(b["y"] - b["r"]), b["r"] * 2, b["r"] * 2)
        if rect.collidelist(solids) != -1 or b["life"] <= 0 or b["y"] > HEIGHT + 100:
            goo_splat(b["x"], b["y"])
            goo.remove(b)
        elif state == "play" and invincible == 0 and rect.colliderect(hero):
            goo_splat(b["x"], b["y"], 20)
            hurt_hero(b["x"])
            goo.remove(b)


def move_boss_body(c):
    """Gravity and tile collisions for Moh (same golden rule as the hero)."""
    r = pygame.Rect(0, 0, CB_W, CB_H)
    r.midbottom = (int(c["x"]), int(c["y"]))
    r.x = r.x + round(c["vx"])
    for block in solids:
        if r.colliderect(block):
            if c["vx"] > 0:
                r.right = block.left
            elif c["vx"] < 0:
                r.left = block.right
            c["vx"] = 0
    c["vy"] = min(MAX_FALL, c["vy"] + GRAVITY)
    r.y = r.y + int(c["vy"])
    c["ground"] = False
    for block in solids:
        if r.colliderect(block):
            if c["vy"] > 0:
                r.bottom = block.top
                c["ground"] = True
            elif c["vy"] < 0:
                r.top = block.bottom
            c["vy"] = 0
    c["x"] = r.centerx
    c["y"] = r.bottom


def boss_teleport():
    """Moh fell in a pit or got left far behind: he pops up on a safe spot behind the hero."""
    c = cb
    spot = trail[0]
    for p in trail:
        if p[0] <= hero.centerx - 420 and (spot[0] > hero.centerx - 420 or p[0] > spot[0]):
            spot = p
    c["x"], c["y"] = spot
    c["vx"] = 0
    c["vy"] = 0
    c["act"] = "run"
    c["tele_cd"] = 90
    sparkle(c["x"], c["y"] - 40, 25, colors=GOO_COLORS)


def update_chaser():
    global hero_vy, shake, boss_hp, boss_hurt, boss_state, boss_timer, boss_x, boss_y
    c = cb
    update_goo()
    dx = hero.centerx - c["x"]
    free = c["stun"] == 0 and intro_timer == 0
    if c["stun"] > 0:
        c["stun"] = c["stun"] - 1
        c["act"] = "run"
    for key in ("slash_cd", "spit_cd", "jump_cd", "tele_cd"):
        if c[key] > 0:
            c[key] = c[key] - 1
    speed = 3 + (boss_max_hp - boss_hp) * 0.6              # faster when hurt

    if c["act"] == "run":
        if free:
            c["face"] = 1 if dx > 0 else -1
            if c["ground"]:
                want = 0
                if abs(dx) > 12:
                    want = c["face"] * speed * (2 if abs(dx) > 360 else 1)    # catches up fast
                c["vx"] = want
                # jump over walls and gaps, or up to a hero standing higher
                front = int(c["x"]) + c["face"] * (CB_W // 2 + 2)
                wall = pygame.Rect(front - 4, int(c["y"]) - CB_H + 14, 8, CB_H - 28).collidelist(solids) != -1
                pit = pygame.Rect(front - 3, int(c["y"]) + 2, 6, 8).collidelist(solids) == -1
                above = hero.bottom < c["y"] - 70 and abs(dx) < 240
                if (wall or pit or above) and c["jump_cd"] == 0:
                    c["vy"] = -17
                    c["ground"] = False
                    c["jump_cd"] = 40
                    c["vx"] = c["face"] * 6
                # attacks
                near_y = abs(hero.centery - (c["y"] - 46)) < 80
                if c["slash_cd"] == 0 and abs(dx) < 95 and near_y:
                    c["act"] = "slash"
                    c["t"] = 0
                    c["hit"] = False
                elif c["spit_cd"] == 0 and 140 < abs(dx) < 650:
                    c["act"] = "spit"
                    c["t"] = 0
            else:
                c["vx"] = c["face"] * 6                     # steer in the air
        else:
            c["vx"] = c["vx"] * 0.85                        # knocked back, then slides to a stop

    elif c["act"] == "slash":                               # raise (0-17), SWING (18-25), recover
        c["t"] = c["t"] + 1
        t = c["t"]
        if c["ground"]:
            c["vx"] = c["face"] * 7 if 18 <= t < 26 else 0
        if 18 <= t < 26 and not c["hit"]:
            sword = pygame.Rect(0, 0, 84, 70)
            if c["face"] > 0:
                sword.midleft = (int(c["x"]) + 10, int(c["y"]) - 56)
            else:
                sword.midright = (int(c["x"]) - 10, int(c["y"]) - 56)
            if invincible == 0 and sword.colliderect(hero):
                hurt_hero(c["x"])
                c["hit"] = True
        if t >= 40:
            c["act"] = "run"
            c["slash_cd"] = 50

    elif c["act"] == "spit":                                # puff the cheeks (0-35), SPIT, wipe mouth
        c["t"] = c["t"] + 1
        if c["ground"]:
            c["vx"] = 0
        if c["t"] == 36:
            shoot_goo()
        if c["t"] >= 58:
            c["act"] = "run"
            c["spit_cd"] = random.randint(110, 190) if boss_hp <= 2 else random.randint(170, 250)

    move_boss_body(c)
    if (c["y"] > HEIGHT + 100 or dx > 750) and c["tele_cd"] == 0 and intro_timer == 0:
        boss_teleport()

    boss.midbottom = (int(c["x"]), int(c["y"]))
    boss_x = c["x"]
    boss_y = c["y"]

    # stomp on his head, or get hurt
    if hero.colliderect(boss) and boss_hurt == 0 and intro_timer == 0:
        if hero_vy > 0 and old_bottom <= boss.top + 18:
            hero_vy = -14                                   # bounce off his head
            shake = 8
            sparkle(hero.centerx, boss.top, 25, speed=6)
            rings.append({"x": hero.centerx, "y": boss.top, "r": 10, "life": 20, "max": 20})
            if hero.centerx > arena_x:                      # only hurts him in the arena
                boss_hp = boss_hp - 1
                boss_hurt = 50
                c["stun"] = 70
                c["act"] = "run"
                c["vx"] = 5 if c["x"] > hero.centerx else -5
                for i in range(5):
                    loose_coins.append(new_loose_coin(boss_x - 12, boss.top,
                                                      random.uniform(-6, 6), random.uniform(-12, -7)))
                if boss_hp == 0:
                    boss_state = "dying"
                    boss_timer = 100
            else:                                           # too early: he just shrugs it off
                boss_hurt = 20
                c["stun"] = 25
        elif invincible == 0 and c["stun"] == 0:
            hurt_hero(c["x"])


# ---------------------------- drawing Moh ----------------------------
def draw_moh(c, cam_x, cam_y, flash, dying):
    f = c["face"]
    x = c["x"] - cam_x
    y = c["y"] + cam_y
    if dying:
        x = x + random.randint(-4, 4)
    moving = c["ground"] and abs(c["vx"]) > 1
    swing = math.sin(tick * 0.45) * 10 if moving else 0
    body = WHITE if flash else (45, 45, 85)
    legs = WHITE if flash else (30, 30, 55)
    # legs (they run!)
    if c["ground"]:
        pygame.draw.line(screen, legs, (x - 7, y - 28), (x - 7 + swing, y - 2), 9)
        pygame.draw.line(screen, legs, (x + 7, y - 28), (x + 7 - swing, y - 2), 9)
    else:
        pygame.draw.line(screen, legs, (x - 7, y - 28), (x - 12, y - 8), 9)
        pygame.draw.line(screen, legs, (x + 7, y - 28), (x + 12, y - 4), 9)
    pygame.draw.rect(screen, body, (x - 18, y - 64, 36, 38), border_radius=8)    # torso

    # head = the photo, with angry eyebrows painted on top
    bob = abs(math.sin(tick * 0.45)) * 3 if moving else 0
    hx = x + (random.randint(-2, 2) if c["act"] == "spit" else 0)
    hy = y - 66 - bob + (3 if c["stun"] > 0 else 0)
    if flash:
        pygame.draw.circle(screen, WHITE, (int(hx), int(hy)), 28)
    else:
        screen.blit(moh_head if f > 0 else moh_head_flip, (hx - 28, hy - 28))
        brow = (35, 20, 15)
        pygame.draw.line(screen, brow, (hx - 24 * f, hy - 15), (hx - 8 * f, hy - 9), 4)
        pygame.draw.line(screen, brow, (hx - 4 * f, hy - 9), (hx + 12 * f, hy - 15), 4)

    # the disgusting part: puffed cheeks, open mouth, drool
    if c["act"] == "spit":
        o = min(1, c["t"] / 20)
        w = 8 + 14 * o
        h = 4 + 12 * o
        my = hy + 13
        if c["t"] > 8:
            for side in (-1, 1):
                pygame.draw.circle(screen, GOO_COLORS[0], (int(hx + side * 17), int(hy + 10)), int(4 + o * 5))
        pygame.draw.ellipse(screen, (40, 70, 15), (hx - w / 2, my - h / 2, w, h))
        pygame.draw.ellipse(screen, GOO_COLORS[0], (hx - w / 2, my - h / 2, w, h), 3)
        for k in (-1, 0, 1):
            drip = 6 + o * 8 + (tick + k * 3) % 5
            pygame.draw.line(screen, GOO_COLORS[0], (hx + k * 5, my + h / 2), (hx + k * 5, my + h / 2 + drip), 3)

    # the sword
    a = -0.6
    if c["act"] == "slash":
        t = c["t"]
        if t < 18:
            a = -0.6 + (-2.2 + 0.6) * t / 17
        elif t < 26:
            a = -2.2 + 3.0 * (t - 18) / 7
        else:
            a = 0.8 - 1.4 * min(1, (t - 26) / 12)
    sx = x + f * 14
    sy = y - 50
    ux = f * math.cos(a)
    uy = math.sin(a)
    hand = (sx + ux * 12, sy + uy * 12)
    pygame.draw.line(screen, body, (sx, sy), hand, 7)                              # arm
    nx, ny = -uy, ux
    base = (hand[0] + ux * 6, hand[1] + uy * 6)
    tip = (hand[0] + ux * 64, hand[1] + uy * 64)
    pygame.draw.line(screen, (110, 70, 40), (hand[0] - ux * 8, hand[1] - uy * 8), hand, 5)   # handle
    blade = [(base[0] + nx * 4, base[1] + ny * 4), tip, (base[0] - nx * 4, base[1] - ny * 4)]
    pygame.draw.polygon(screen, (205, 210, 220), blade)
    pygame.draw.polygon(screen, (90, 90, 110), blade, 2)
    pygame.draw.line(screen, GOLD, (base[0] + nx * 10, base[1] + ny * 10),
                     (base[0] - nx * 10, base[1] - ny * 10), 4)                    # guard
    if c["act"] == "slash" and 18 <= c["t"] < 27:                                   # swoosh
        prev = (hand[0] + f * math.cos(a - 0.8) * 64, hand[1] + math.sin(a - 0.8) * 64)
        pygame.draw.line(screen, WHITE, tip, prev, 5)

    if c["stun"] > 0:                                                               # dizzy stars
        for k in range(3):
            ang = tick * 0.15 + k * 2.1
            pygame.draw.circle(screen, YELLOW, (int(hx + math.cos(ang) * 24), int(hy - 34 + math.sin(ang) * 6)), 4)


def draw_goo(b, cam_x, cam_y):
    gx = int(b["x"] - cam_x)
    gy = int(b["y"] + cam_y)
    pygame.draw.circle(screen, (80, 140, 30), (gx, gy), b["r"] + 2)
    pygame.draw.circle(screen, GOO_COLORS[0], (gx, gy), b["r"])
    pygame.draw.circle(screen, GOO_COLORS[3], (gx - 4, gy - 4), 4)
    pygame.draw.circle(screen, GOO_COLORS[2], (int(gx - b["vx"] * 2), int(gy - b["vy"] * 2)), b["r"] // 2)


start_level()
FLOOR_Y = 560          # where the boss walks (top of row 14)
facing_right = True
look_x = 0             # which way the boss looks: -1 left, 1 right
move_x = 0
anim_timer = 0
anim_frame = 0

# ================= THE MENU =================
# A tiny picture of each level, made from its letters (3 pixels per tile)
THUMB_COLORS = {"G": (90, 200, 90), "D": (140, 95, 60), "c": YELLOW,
                "S": RED, "^": GREY, "B": (255, 170, 0), "P": WHITE}
thumbnails = []
for level in LEVELS:
    level_map = level["map"]
    mini = pygame.Surface((len(level_map[0]) * 3, len(level_map) * 3))
    mini.fill((120, 190, 255))
    for row_number, row in enumerate(level_map):
        for col_number, letter in enumerate(row):
            if letter in THUMB_COLORS:
                size = 9 if letter == "B" else 3          # the boss is BIG
                mini.fill(THUMB_COLORS[letter],
                          (col_number * 3, row_number * 3 - size + 3, size, size))
    scale = min(104 / mini.get_width(), 64 / mini.get_height())
    new_size = (int(mini.get_width() * scale), int(mini.get_height() * scale))
    thumbnails.append(pygame.transform.scale(mini, new_size))

# where each level card sits on the screen
CARD_W = 120
CARD_H = 160
GAP = 10
cards_left = (WIDTH - (len(LEVELS) * CARD_W + (len(LEVELS) - 1) * GAP)) // 2
card_rects = []
for i in range(len(LEVELS)):
    card_rects.append(pygame.Rect(cards_left + i * (CARD_W + GAP), 250, CARD_W, CARD_H))

menu_choice = 0
completed = set()       # levels finished since the game started (they get a tick)
state = "menu"


def play_level(number):
    global level_number, total_score
    level_number = number
    total_score = 0
    start_level()


def draw_menu():
    screen.blit(bg_hills, (0, 0))
    cloud_x = -(tick * 0.5) % WIDTH
    screen.blit(clouds_img, (cloud_x - WIDTH, 0))
    screen.blit(clouds_img, (cloud_x, 0))
    for x in range(0, WIDTH, TILE):                     # a strip of ground
        screen.blit(grass_img, (x, HEIGHT - TILE))

    # the hero takes a walk along the bottom
    walk_x = (tick * 2) % (WIDTH + 80) - 40
    pic = hero_frames[1 + (tick // 5) % 4]
    screen.blit(pic, (walk_x, HEIGHT - TILE - pic.get_height()))

    # title, bobbing up and down, with a big spinning coin on each side
    bob = math.sin(tick * 0.05) * 6
    title = big_font.render("COIN QUEST", True, YELLOW)
    shadow = big_font.render("COIN QUEST", True, DARK)
    tx = WIDTH // 2 - title.get_width() // 2
    screen.blit(shadow, (tx + 4, 74 + bob))
    screen.blit(title, (tx, 70 + bob))
    big_coin = pygame.transform.scale(coin_frames[(tick // 8) % 4], (60, 60))
    screen.blit(big_coin, (tx - 80, 76 + bob))
    screen.blit(big_coin, (tx + title.get_width() + 20, 76 + bob))
    sub = font.render("Choose a level", True, WHITE)
    screen.blit(sub, (WIDTH // 2 - sub.get_width() // 2, 180))

    for i, rect in enumerate(card_rects):
        selected = i == menu_choice
        card = rect.copy()
        if selected:
            card.y = card.y - 10 + int(math.sin(tick * 0.1) * 3)   # lift the chosen card
        panel = pygame.Surface(card.size)
        panel.set_alpha(225 if selected else 170)
        panel.fill(DARK)
        screen.blit(panel, card.topleft)
        if LEVELS[i].get("boss", False):
            border = RED
        elif selected:
            border = YELLOW
        else:
            border = GREY
        pygame.draw.rect(screen, border, card, 4 if selected else 2, border_radius=8)

        thumb = thumbnails[i]
        screen.blit(thumb, (card.centerx - thumb.get_width() // 2, card.y + 12))

        number = font.render("Level " + str(i + 1), True, YELLOW if selected else WHITE)
        screen.blit(number, (card.centerx - number.get_width() // 2, card.y + 84))
        short_name = LEVELS[i]["name"].split(": ")[1]
        name = small_font.render(short_name, True, WHITE)
        if name.get_width() > CARD_W - 10:
            name = pygame.transform.smoothscale(name, (CARD_W - 10, name.get_height()))
        screen.blit(name, (card.centerx - name.get_width() // 2, card.y + 122))

        if i in completed:                              # a green tick
            pygame.draw.circle(screen, (60, 190, 90), (card.right - 6, card.top + 6), 14)
            pygame.draw.lines(screen, WHITE, False, [(card.right - 13, card.top + 6),
                              (card.right - 8, card.top + 12), (card.right + 1, card.top)], 4)
        if LEVELS[i].get("boss", False):
            tag = small_font.render("BOSS", True, WHITE)
            pygame.draw.rect(screen, RED, (card.centerx - 30, card.bottom - 12, 60, 24), border_radius=6)
            screen.blit(tag, (card.centerx - tag.get_width() // 2, card.bottom - 11))

    help1 = small_font.render("LEFT / RIGHT or 1-6 to choose   -   ENTER to play   -   or click a level", True, DARK)
    screen.blit(help1, (WIDTH // 2 - help1.get_width() // 2, 446))
    help2 = small_font.render("Arrows move  -  SPACE jumps (twice!)  -  R restarts  -  ESC = menu", True, DARK)
    screen.blit(help2, (WIDTH // 2 - help2.get_width() // 2, 476))


running = True
while running:
    tick = tick + 1

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # ---- keys and mouse on the MENU ----
        elif state == "menu":
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_LEFT, pygame.K_a):
                    menu_choice = (menu_choice - 1) % len(LEVELS)
                elif event.key in (pygame.K_RIGHT, pygame.K_d):
                    menu_choice = (menu_choice + 1) % len(LEVELS)
                elif pygame.K_1 <= event.key < pygame.K_1 + len(LEVELS):
                    menu_choice = event.key - pygame.K_1
                elif event.key in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE):
                    play_level(menu_choice)
                elif event.key == pygame.K_ESCAPE:
                    running = False
            if event.type == pygame.MOUSEMOTION:
                for i, rect in enumerate(card_rects):
                    if rect.collidepoint(event.pos):
                        menu_choice = i
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for i, rect in enumerate(card_rects):
                    if rect.collidepoint(event.pos):
                        play_level(i)

        # ---- keys in the GAME ----
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                menu_choice = level_number
                state = "menu"
            if event.key in (pygame.K_SPACE, pygame.K_UP) and state == "play":
                if on_ground:
                    hero_vy = JUMP_POWER
                elif air_jumps > 0:                 # DOUBLE JUMP: jump again in mid-air
                    hero_vy = JUMP_POWER
                    air_jumps = air_jumps - 1
                    sparkle(hero.centerx, hero.bottom, 12, colors=(WHITE, (180, 220, 255)))
            if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER) and state == "won" \
                    and level_number + 1 < len(LEVELS):
                level_number = level_number + 1
                start_level()
            if event.key == pygame.K_r:
                if state == "won":              # play the whole game again
                    play_level(0)
                else:                           # restart just this level
                    total_score = level_start_score
                    start_level()

    if state == "menu":
        draw_menu()
        pygame.display.flip()
        clock.tick(60)
        continue                                # skip the game until a level is picked

    move_x = 0
    if state == "play":
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            move_x = -HERO_SPEED
            facing_right = False
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            move_x = HERO_SPEED
            facing_right = True

        # 1) sideways, then 2) up/down  - the golden rule
        step_x = move_x + int(push_x)
        push_x = push_x * 0.85              # being pushed back slows down
        if abs(push_x) < 1:
            push_x = 0
        hero.x = hero.x + step_x
        for block in solids:
            if hero.colliderect(block):
                if step_x > 0:
                    hero.right = block.left
                elif step_x < 0:
                    hero.left = block.right

        hero_vy = hero_vy + GRAVITY
        if hero_vy > MAX_FALL:
            hero_vy = MAX_FALL
        old_bottom = hero.bottom
        hero.y = hero.y + hero_vy
        on_ground = False
        for block in solids:
            if hero.colliderect(block):
                if hero_vy > 0:
                    hero.bottom = block.top
                    on_ground = True
                    air_jumps = MAX_AIR_JUMPS
                elif hero_vy < 0:
                    hero.top = block.bottom
                hero_vy = 0

        if hero.left < 0:
            hero.left = 0
        if hero.right > LEVEL_WIDTH:
            hero.right = LEVEL_WIDTH
        if hero.top > HEIGHT + 200:            # fell in a pit
            if is_chaser:
                hero_fell()
            else:
                respawn()
        if is_chaser:                          # remember safe spots (Moh uses them too)
            safe_timer = safe_timer + 1 if on_ground else 0
            if safe_timer == 6:
                trail.append(hero.midbottom)
            if safe_timer == 25 and not any(abs(sp.centerx - hero.centerx) < 90 and
                                            abs(sp.centery - hero.centery) < 120 for sp in spikes):
                safe_pos = hero.midbottom

        # ---- SPRINGS: land on one = super jump ----
        for i, spring in enumerate(springs):
            if hero.colliderect(spring) and hero_vy >= 0:
                hero_vy = SPRING_POWER
                air_jumps = MAX_AIR_JUMPS
                spring_squash[i] = 8
                sparkle(spring.centerx, spring.top, 8, colors=(WHITE, RED))

        # ---- SPIKES: back to the start ----
        for spike in spikes:
            if hero.colliderect(spike):
                if is_chaser:                  # no going back to the start here: ouch, and keep going
                    if invincible == 0:
                        sparkle(hero.centerx, hero.centery, 20, colors=(RED, WHITE))
                        hurt_hero(spike.centerx)
                else:
                    sparkle(hero.centerx, hero.centery, 20, colors=(RED, WHITE))
                    respawn()
                break

        # ---- COLLECT COINS ----
        for coin in coins[:]:
            if hero.colliderect(coin):
                coins.remove(coin)
                total_score = total_score + 1
                sparkle(coin.centerx, coin.centery, 10)
                popups.append({"x": coin.centerx, "y": coin.top, "life": 40})

        if is_boss_level == False and len(coins) == 0:
            state = "complete"
            state_timer = 120
            completed.add(level_number)
            sparkle(hero.centerx, hero.centery, 40, speed=7)

        if invincible > 0:
            invincible = invincible - 1

        anim_timer = anim_timer + 1
        if anim_timer >= 5:
            anim_timer = 0
            anim_frame = anim_frame + 1

    # ================= THE BOSS =================
    if is_boss_level and state == "play":
        look_x = 1 if hero.centerx > boss_x else -1
        if boss_hurt > 0:
            boss_hurt = boss_hurt - 1
        if boss_squash > 0:
            boss_squash = boss_squash - 1

        if boss_state == "alive" and is_chaser:
            update_chaser()

        elif boss_state == "alive":
            speed = 1.5 + (5 - boss_hp) * 0.6          # faster when hurt
            if boss_on_ground:
                # walk towards the hero
                if abs(hero.centerx - boss_x) > 10:
                    boss_dir = look_x
                boss_x = boss_x + boss_dir * speed
                boss_jump_timer = boss_jump_timer - 1
                if boss_jump_timer <= 0:                 # BIG JUMP at the hero
                    boss_vy = -15
                    boss_vx = max(-6, min(6, (hero.centerx - boss_x) / 30))
                    boss_on_ground = False
                    boss_jump_timer = 70 + boss_hp * 20
            else:
                boss_vy = boss_vy + 0.6
                boss_x = boss_x + boss_vx
                boss_y = boss_y + boss_vy
                if boss_y >= FLOOR_Y:                    # SLAM!
                    boss_y = FLOOR_Y
                    boss_on_ground = True
                    boss_squash = 12
                    shake = 10
                    for i in range(12):
                        particles.append({"x": boss_x + random.randint(-40, 40), "y": FLOOR_Y,
                                          "vx": random.uniform(-3, 3), "vy": random.uniform(-3, -1),
                                          "life": 30, "max": 30, "color": (150, 120, 90), "size": 5})
                    if boss_hp <= 3:                     # shockwaves along the floor: JUMP!
                        shockwaves.append({"x": boss_x - 40, "dir": -1})
                        shockwaves.append({"x": boss_x + 40, "dir": 1})
            boss_x = max(44, min(LEVEL_WIDTH - 44, boss_x))
            boss.midbottom = (int(boss_x), int(boss_y))

            # stomp on his head, or get hurt
            if hero.colliderect(boss) and boss_hurt == 0:
                if hero_vy > 0 and old_bottom <= boss.top + 14:
                    boss_hp = boss_hp - 1
                    boss_hurt = 50
                    hero_vy = -14                          # bounce off his head
                    shake = 8
                    sparkle(hero.centerx, boss.top, 25, speed=6)
                    rings.append({"x": hero.centerx, "y": boss.top, "r": 10, "life": 20, "max": 20})
                    for i in range(5):                     # he drops some coins
                        loose_coins.append(new_loose_coin(boss_x - 12, boss.top,
                                                          random.uniform(-6, 6),
                                                          random.uniform(-12, -7)))
                    if boss_hp == 0:
                        boss_state = "dying"
                        boss_timer = 100
                elif invincible == 0:
                    hurt_hero(boss_x)

        elif boss_state == "dying":                        # spin, shake, leak coins...
            boss_timer = boss_timer - 1
            shake = 4
            if boss_timer % 6 == 0:
                loose_coins.append(new_loose_coin(boss_x - 12, boss.centery,
                                                  random.uniform(-5, 5), random.uniform(-10, -5)))
                sparkle(boss_x, boss.centery, 6)
            if boss_timer <= 0:                           # ...then KABOOM!
                boss_state = "exploded"
                boss_timer = 0
                shake = 25
                white_flash = 200
                for i in range(6):
                    booms.append({"x": boss_x + random.randint(-50, 50),
                                  "y": boss.centery + random.randint(-50, 50),
                                  "frame": -i * 3, "size": random.randint(110, 190)})
                for i in range(70):                        # a FOUNTAIN of coins
                    loose_coins.append(new_loose_coin(boss_x - 12, boss.centery,
                                                      random.uniform(-9, 9),
                                                      random.uniform(-19, -6)))
                sparkle(boss_x, boss.centery, 80, speed=10)
                for i in range(3):
                    rings.append({"x": boss_x, "y": boss.centery, "r": 10 - i * 30,
                                  "life": 40, "max": 40})

        elif boss_state == "exploded":
            boss_timer = boss_timer + 1
            if boss_timer > 400:                   # any coin stuck somewhere? count it anyway
                total_score = total_score + len(loose_coins)
                loose_coins.clear()
            if len(loose_coins) == 0 and boss_timer > 60:
                state = "won"
                state_timer = 0
                completed.add(level_number)

        # shockwaves
        for wave in shockwaves[:]:
            wave["x"] = wave["x"] + wave["dir"] * 6
            wave_rect = pygame.Rect(wave["x"] - 14, FLOOR_Y - 22, 28, 22)
            if wave["x"] < -20 or wave["x"] > LEVEL_WIDTH + 20:
                shockwaves.remove(wave)
            elif hero.colliderect(wave_rect) and invincible == 0:
                hurt_hero(wave["x"] - wave["dir"] * 20)
        if boss_state != "alive":
            shockwaves.clear()
            goo.clear()

        if hearts <= 0:                                    # out of hearts: try again
            total_score = level_start_score
            start_level()

    # ---- LOOSE COINS: fly, bounce, and later fly to the hero (magnet!) ----
    magnet = boss_state == "exploded" and boss_timer > 70
    for c in loose_coins[:]:
        c["age"] = c["age"] + 1
        if magnet:
            dx = hero.centerx - (c["x"] + 12)
            dy = hero.centery - (c["y"] + 12)
            dist = max(1, math.hypot(dx, dy))
            c["vx"] = c["vx"] * 0.9 + dx / dist * 1.6
            c["vy"] = c["vy"] * 0.9 + dy / dist * 1.6
            c["x"] = c["x"] + c["vx"]
            c["y"] = c["y"] + c["vy"]
        else:
            c["vy"] = c["vy"] + 0.4
            c["x"] = c["x"] + c["vx"]
            r = pygame.Rect(int(c["x"]), int(c["y"]), 24, 24)
            if r.collidelist(solids) != -1 or c["x"] < 0 or c["x"] > LEVEL_WIDTH - 24:
                c["x"] = c["x"] - c["vx"]
                c["vx"] = -c["vx"] * 0.7
            c["y"] = c["y"] + c["vy"]
            r = pygame.Rect(int(c["x"]), int(c["y"]), 24, 24)
            if r.collidelist(solids) != -1:
                c["y"] = c["y"] - c["vy"]
                if c["vy"] > 2:
                    c["vy"] = -c["vy"] * 0.55              # boing
                    c["vx"] = c["vx"] * 0.8
                else:
                    c["vy"] = 0
                    c["vx"] = c["vx"] * 0.9
        coin_rect = pygame.Rect(int(c["x"]), int(c["y"]), 24, 24)
        if state == "play" and c["age"] > 15 and hero.inflate(10, 10).colliderect(coin_rect):
            loose_coins.remove(c)
            total_score = total_score + 1
            sparkle(coin_rect.centerx, coin_rect.centery, 6)
            popups.append({"x": coin_rect.centerx, "y": coin_rect.top, "life": 40})

    # ---- particles, popups, explosions ----
    for p in particles[:]:
        p["x"] = p["x"] + p["vx"]
        p["y"] = p["y"] + p["vy"]
        p["vy"] = p["vy"] + 0.15
        p["life"] = p["life"] - 1
        if p["life"] <= 0:
            particles.remove(p)
    for pop in popups[:]:
        pop["y"] = pop["y"] - 1
        pop["life"] = pop["life"] - 1
        if pop["life"] <= 0:
            popups.remove(pop)
    for b in booms[:]:
        b["frame"] = b["frame"] + 0.25
        if b["frame"] >= len(boom_frames):
            booms.remove(b)
    for ring in rings[:]:
        ring["r"] = ring["r"] + 9
        ring["life"] = ring["life"] - 1
        if ring["life"] <= 0:
            rings.remove(ring)
    for key in list(spring_squash):
        spring_squash[key] = spring_squash[key] - 1
        if spring_squash[key] <= 0:
            del spring_squash[key]
    if intro_timer > 0:
        intro_timer = intro_timer - 1
    if shake > 0:
        shake = shake - 1
    if white_flash > 0:
        white_flash = max(0, white_flash - 8)

    # ---- level complete: wait a little, then the next level ----
    if state == "complete":
        state_timer = state_timer - 1
        if tick % 4 == 0:
            sparkle(camera_x + random.randint(100, 700), random.randint(80, 300), 6, speed=5)
        if state_timer <= 0:
            level_number = level_number + 1
            start_level()

    if state == "won" and tick % 3 == 0:                # confetti!
        hue = random.choice([(255, 80, 80), (80, 200, 255), (120, 230, 120), YELLOW, (230, 120, 255)])
        particles.append({"x": camera_x + random.randint(0, WIDTH), "y": -10,
                          "vx": random.uniform(-1, 1), "vy": random.uniform(1, 3),
                          "life": 200, "max": 200, "color": hue, "size": 4})

    # ---- THE CAMERA ----
    camera_x = hero.centerx - WIDTH // 2
    if camera_x < 0:
        camera_x = 0
    if camera_x > LEVEL_WIDTH - WIDTH:
        camera_x = LEVEL_WIDTH - WIDTH

    # shake = move the camera a tiny random bit every frame
    cam_x = camera_x + random.randint(-shake, shake) // 2
    cam_y = random.randint(-shake, shake) // 2

    # ================= DRAW =================
    screen.blit(bg_hills, (0, 0))
    if is_boss_level:                                   # a stormy sky for the boss
        storm = pygame.Surface((WIDTH, HEIGHT))
        storm.set_alpha(110)
        storm.fill((60, 20, 70))
        screen.blit(storm, (0, 0))

    cloud_x = -(camera_x * 0.3) % WIDTH
    screen.blit(clouds_img, (cloud_x - WIDTH, 0))
    screen.blit(clouds_img, (cloud_x, 0))

    for img, x, y in tiles_to_draw:
        if -TILE <= x - cam_x <= WIDTH:
            screen.blit(img, (x - cam_x, y + cam_y))

    for i, spring in enumerate(springs):
        draw_spring(spring.x - cam_x, spring.y - 8 + cam_y, i in spring_squash)
    for spike in spikes:
        draw_spikes(spike.x - cam_x + 1, spike.y + cam_y)

    coin_pic = coin_frames[(tick // 6) % len(coin_frames)]
    for coin in coins:
        bob = math.sin(tick * 0.08 + coin.x) * 3       # coins float up and down
        screen.blit(coin_pic, (coin.x - cam_x, coin.y + bob + cam_y))

    for wave in shockwaves:
        wx = wave["x"] - cam_x
        h = 18 + math.sin(tick * 0.6) * 4
        pygame.draw.polygon(screen, (230, 200, 160),
                            [(wx - 16, FLOOR_Y + cam_y), (wx, FLOOR_Y - h + cam_y), (wx + 16, FLOOR_Y + cam_y)])
        pygame.draw.polygon(screen, (150, 110, 80),
                            [(wx - 16, FLOOR_Y + cam_y), (wx, FLOOR_Y - h + cam_y), (wx + 16, FLOOR_Y + cam_y)], 2)

    # the finish line of the parkour: the flag where the arena starts
    if is_chaser:
        fx = arena_x - cam_x
        pygame.draw.line(screen, WHITE, (fx, FLOOR_Y + cam_y), (fx, FLOOR_Y - 150 + cam_y), 4)
        pygame.draw.polygon(screen, RED, [(fx + 2, FLOOR_Y - 150 + cam_y), (fx + 62, FLOOR_Y - 130 + cam_y),
                                          (fx + 2, FLOOR_Y - 110 + cam_y)])

    # the boss
    if is_chaser and boss_state in ("alive", "dying"):
        draw_moh(cb, cam_x, cam_y, boss_hurt > 0 and (tick // 4) % 2 == 0 or boss_state == "dying" and (tick // 3) % 2 == 0,
                 boss_state == "dying")
    elif boss_state in ("alive", "dying"):
        w = 88
        h = 88
        if boss_squash > 0:                             # squash when he lands
            w = 88 + boss_squash * 2
            h = 88 - boss_squash * 2
        elif boss_on_ground == False:                   # stretch in the air
            w = 80
            h = 96
        bx = boss_x - cam_x
        if boss_state == "dying":
            w = 88 * abs(math.cos(tick * 0.35))         # SPIN!
            bx = bx + random.randint(-4, 4)
        bob = math.sin(tick * 0.15) * 3 if boss_on_ground else 0
        flash = boss_hurt > 0 and (tick // 4) % 2 == 0
        draw_boss(bx, boss_y + cam_y, w, h + bob, look_x, flash, boss_hp <= 2)

    # loose coins (each one spins at its own pace)
    for c in loose_coins:
        pic = coin_frames[(tick // 4 + c["spin"]) % 4]
        screen.blit(pic, (c["x"] - cam_x, c["y"] + cam_y))

    for b in goo:
        draw_goo(b, cam_x, cam_y)

    # the hero (blinks while invincible)
    if invincible == 0 or (tick // 4) % 2 == 0:
        if on_ground == False:
            pic = hero_frames[5]
        elif move_x != 0:
            pic = hero_frames[1 + anim_frame % 4]
        else:
            pic = hero_frames[0]
        if facing_right == False:
            pic = pygame.transform.flip(pic, True, False)
        screen.blit(pic, (hero.x - cam_x, hero.y + cam_y))

    # golden rays spinning out of the explosion
    if boss_state == "exploded" and boss_timer < 50:
        length = boss_timer * 18
        for i in range(12):
            angle = i * math.pi / 6 + boss_timer * 0.03
            ex = boss_x - cam_x + math.cos(angle) * length
            ey = boss.centery + cam_y + math.sin(angle) * length
            pygame.draw.line(screen, LIGHT_GOLD, (boss_x - cam_x, boss.centery + cam_y), (ex, ey),
                             max(1, 10 - boss_timer // 5))

    for ring in rings:
        if ring["r"] > 0:
            width = max(1, int(8 * ring["life"] / ring["max"]))
            pygame.draw.circle(screen, WHITE, (int(ring["x"] - cam_x), int(ring["y"] + cam_y)),
                               int(ring["r"]), width)

    for b in booms:
        if b["frame"] >= 0:
            pic = pygame.transform.smoothscale(boom_frames[int(b["frame"])], (b["size"], b["size"]))
            screen.blit(pic, (b["x"] - b["size"] // 2 - cam_x, b["y"] - b["size"] // 2 + cam_y))

    for p in particles:
        size = max(1, int(p["size"] * p["life"] / p["max"]))
        pygame.draw.circle(screen, p["color"], (int(p["x"] - cam_x), int(p["y"] + cam_y)), size)

    for pop in popups:
        txt = small_font.render("+1", True, YELLOW)
        screen.blit(txt, (pop["x"] - cam_x - txt.get_width() // 2, pop["y"] + cam_y))

    if white_flash > 0:
        flash_surf = pygame.Surface((WIDTH, HEIGHT))
        flash_surf.fill(WHITE)
        flash_surf.set_alpha(white_flash)
        screen.blit(flash_surf, (0, 0))

    # ---- HUD (heads-up display) ----
    hud = "Level " + str(level_number + 1) + "/" + str(len(LEVELS)) + "    Coins: " + str(total_score)
    if is_boss_level == False:
        got = level_coins_total - len(coins)
        hud = hud + "    This level: " + str(got) + " / " + str(level_coins_total)
    screen.blit(font.render(hud, True, DARK), (12, 12))

    if is_boss_level:
        for i in range(3):
            draw_heart(12 + i * 32, 52, i < hearts)
        if boss_state == "alive":
            panel = pygame.Surface((330, 54))
            panel.set_alpha(170)
            panel.fill(DARK)
            screen.blit(panel, (WIDTH // 2 - 165, 44))
            name = small_font.render(LEVELS[level_number].get("boss_name", "KING COIN"), True, YELLOW)
            screen.blit(name, (WIDTH // 2 - name.get_width() // 2, 50))
            pygame.draw.rect(screen, DARK, (WIDTH // 2 - 152, 74, 304, 18), border_radius=6)
            pygame.draw.rect(screen, RED, (WIDTH // 2 - 150, 76, 300 * boss_hp // boss_max_hp, 14), border_radius=5)

    if is_chaser and boss_state == "alive" and hero.centerx < arena_x:
        hint = small_font.render("RUN to the flag!  You can't hurt him yet.", True, YELLOW)
        hint_shadow = small_font.render("RUN to the flag!  You can't hurt him yet.", True, DARK)
        screen.blit(hint_shadow, (WIDTH // 2 - hint.get_width() // 2 + 2, 104))
        screen.blit(hint, (WIDTH // 2 - hint.get_width() // 2, 102))

    # level name at the start
    if intro_timer > 0 and state == "play":
        name = LEVELS[level_number]["name"]
        title_font = big_font
        if big_font.size(name)[0] > WIDTH - 40:        # too wide? use smaller letters
            title_font = pygame.font.SysFont("Arial", 44, bold=True)
        title = title_font.render(name, True, WHITE)
        shadow = title_font.render(name, True, DARK)
        alpha = min(255, intro_timer * 6)
        title.set_alpha(alpha)
        shadow.set_alpha(alpha)
        tx = WIDTH // 2 - title.get_width() // 2
        screen.blit(shadow, (tx + 3, 203))
        screen.blit(title, (tx, 200))
        if is_boss_level:
            tip = font.render(LEVELS[level_number].get("tip", "Jump on his head!"), True, YELLOW)
            tip.set_alpha(alpha)
            screen.blit(tip, (WIDTH // 2 - tip.get_width() // 2, 290))

    if state == "complete":
        text = big_font.render("LEVEL COMPLETE!", True, YELLOW)
        screen.blit(text, (WIDTH // 2 - text.get_width() // 2, 220))

    if state == "won":
        box = pygame.Surface((560, 240))
        box.set_alpha(220)
        box.fill(DARK)
        screen.blit(box, (WIDTH // 2 - 280, 180))
        win_text = big_font.render("YOU WIN!", True, YELLOW)
        screen.blit(win_text, (WIDTH // 2 - win_text.get_width() // 2, 200))
        sub = font.render(LEVELS[level_number].get("win_text", "You did it!") + " " + str(total_score) + " coins!", True, WHITE)
        screen.blit(sub, (WIDTH // 2 - sub.get_width() // 2, 290))
        line_y = 330
        if level_number + 1 < len(LEVELS):
            sub3 = font.render("ENTER = next level", True, YELLOW)
            screen.blit(sub3, (WIDTH // 2 - sub3.get_width() // 2, line_y))
            line_y = line_y + 36
        sub2 = font.render("R = play again     ESC = menu", True, WHITE)
        screen.blit(sub2, (WIDTH // 2 - sub2.get_width() // 2, line_y))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
