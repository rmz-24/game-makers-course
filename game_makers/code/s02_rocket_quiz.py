# ==================================================================
#  GAME MAKERS  -  SESSION 2: Ask & Decide
#  New ideas: input(), int(), if / elif / else
#  RUN IT:  python s02_rocket_quiz.py
# ==================================================================

name = input("What is your name? ")
print("Welcome to the Rocket Ride,", name)

# input() ALWAYS gives you text, even if the player types a number.
# int() turns text into a real number so we can compare it.
height_text = input("How tall are you in cm? ")
height = int(height_text)

# if / elif / else: the computer picks ONE path.
if height >= 140:
    print("You can ride the BIG rocket!")
elif height >= 100:
    print("You can ride the MEDIUM rocket!")
else:
    print("You can ride the baby rocket. Zoom!")

# A tiny quiz. Notice: == (two equals) means "is it the same?"
score = 0
answer = input("Quick question! What is 6 x 7? ")
if answer == "42":
    print("Correct! +1 point")
    score = score + 1
else:
    print("Not quite. It is 42.")

print("Your score:", score)
