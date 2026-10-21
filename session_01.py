# ==================================================================
#  SPACE DEFENDER  -  SESSION 02/10
#  Decisions & Loops: Guess the Number
# ------------------------------------------------------------------
#  The computer picks a secret number. Can you find it?
#
#  RUN IT:  python session_02.py
# ==================================================================

import random

def welcome():
    print("=================================")
    print("   🎯 GUESS THE NUMBER GAME")
    print("=================================")
    print("I picked a number between 1 and 20.")
    print("Can you guess it?")
    print()

# Show the welcome message
welcome()

# Computer picks a secret number
secret  = random.randint(1, 20)
guesses = 0
found   = False

# Keep asking until the player guesses right
while not found:
    guess = input("Your guess: ")
    guess = int(guess)
    guesses = guesses + 1

    if guess == secret:
        found = True
        print("🎉 YES! You got it!")
        print("It took you", guesses, "guesses.")
    elif guess < secret:
        print("Too low! Try higher. ⬆️")
    else:
        print("Too high! Try lower. ⬇️")

print("Thanks for playing!")
