# ==================================================================
#  GAME MAKERS  -  SESSION 2: Build a Real Game & Create
#  New ideas: for loop, while loop, random
#  RUN IT:  python s02_guess_the_number.py
# ==================================================================

import random

# A for loop repeats a set number of times.
for i in range(3):
    print("Get ready...", 3 - i)
print("GO!")
print()

print("I picked a secret number between 1 and 20.")
secret = random.randint(1, 20)     # the computer picks a random number
tries = 0
found = False

# A while loop repeats UNTIL something changes.
while found == False:
    guess = int(input("Your guess: "))
    tries = tries + 1

    if guess == secret:
        found = True
        print("YES! You got it in", tries, "tries!")
    elif guess < secret:
        print("Too low. Try higher!")
    else:
        print("Too high. Try lower!")

print("Thanks for playing!")
