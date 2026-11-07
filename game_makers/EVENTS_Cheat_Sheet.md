# ⚡ Events Cheat Sheet

**An event is something that happens that your game can react to:** a key tap, a mouse click, the close button.
Every frame, pygame hands you a list of everything that happened since the last frame. You look through it and decide what to do.

```python
for event in pygame.event.get():      # "What happened since last frame?"
    if event.type == pygame.QUIT:     # "Was it THIS kind of thing?"
        running = False               # "Then do THIS."
```

**Real life:** a doorbell. The *event* is "someone pressed the bell". Your *reaction* is "go and open the door".

## The events we use

| Event | When it happens | Used in |
|---|---|---|
| `pygame.QUIT` | The player clicks the window's X button | every game |
| `pygame.KEYDOWN` | A key is **tapped** (once per press) | Sessions 6-13 |
| `pygame.KEYUP` | A key is **let go** | extra |
| `pygame.MOUSEBUTTONDOWN` | A mouse button is **clicked** | extra |
| `pygame.MOUSEMOTION` | The mouse **moves** | extra |

## 1. QUIT: the close button

```python
for event in pygame.event.get():
    if event.type == pygame.QUIT:
        running = False
```

Without this, the X button does nothing and the window won't close.

## 2. KEYDOWN: one tap = one event

```python
for event in pygame.event.get():
    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_SPACE:
            bullets.append(pygame.Rect(ship.centerx, ship.top, 6, 14))   # one bullet
```

`event.key` tells you **which** key. Common ones:

| Key | Name |
|---|---|
| Space | `pygame.K_SPACE` |
| Arrows | `pygame.K_LEFT` `pygame.K_RIGHT` `pygame.K_UP` `pygame.K_DOWN` |
| Letters | `pygame.K_a` `pygame.K_d` `pygame.K_r` (lowercase letter) |
| Enter | `pygame.K_RETURN` |
| Escape | `pygame.K_ESCAPE` |

Use it for **one thing per press**: shoot, jump, restart.

```python
if event.key == pygame.K_r and game_over == True:   # press R to restart
    restart_game()
```

## 3. KEYUP: the key is released

```python
if event.type == pygame.KEYUP:
    if event.key == pygame.K_SPACE:
        print("You let go of space!")
```

Use it for things like "stop charging when the key is released".

## 4. MOUSEBUTTONDOWN: a click

```python
if event.type == pygame.MOUSEBUTTONDOWN:
    print("Clicked at", event.pos)        # event.pos is (x, y)
    if event.button == 1:                 # 1 = left, 2 = middle, 3 = right
        print("Left click!")
```

## 5. MOUSEMOTION: the mouse moved

```python
if event.type == pygame.MOUSEMOTION:
    print("Mouse is now at", event.pos)
```

## ⚠️ Events vs "is it held down?"

Events fire **once**, at the moment something happens. To ask *"is this key down right now?"* use these instead. They are **not events**, so they go outside the `for event` loop:

```python
keys = pygame.key.get_pressed()
if keys[pygame.K_LEFT]:
    ship.x -= 5                           # keeps moving while held

mouse_pos = pygame.mouse.get_pos()        # where is the mouse right now?
if pygame.mouse.get_pressed()[0]:         # is the left button held right now?
    print("Holding left click")
```

| I want to... | Use |
|---|---|
| Move while a key is held | `key.get_pressed()` |
| Shoot / jump **once** per tap | `KEYDOWN` |
| Close the window | `QUIT` |
| Follow the mouse every frame | `mouse.get_pos()` |
| React to a click | `MOUSEBUTTONDOWN` |

**Try it:** hold Space. With `KEYDOWN` you fire **one** bullet. With `get_pressed()` you fire **a bullet every frame**, about 60 a second!

## Where it goes in the game loop

```python
while running:
    # 1. CHECK: events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            ...                           # taps go here

    # 2. UPDATE: held keys, movement
    keys = pygame.key.get_pressed()
    ...

    # 3. DRAW
    screen.fill((10, 10, 40))
    pygame.display.flip()
    clock.tick(60)
```

## 🛠️ Debug trick: see every event

```python
for event in pygame.event.get():
    print(event)          # look at the terminal while you press keys and click!
```

## Common mistakes

- Writing `pygame.KEYDOWN` instead of `event.type == pygame.KEYDOWN`. The `if` needs a question with a True/False answer.
- Putting `pygame.event.get()` in two places. The first one takes all the events, so the second sees nothing.
- Using `KEYDOWN` for walking. You'd have to tap again for every step.
- Forgetting `QUIT`, so the window can't be closed.
