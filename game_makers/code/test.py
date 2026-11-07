import random
secret = random.randint(1, 20)
print("number: ", secret)
guess = int(input("Enter your guess:"))
while guess != secret:
    if guess < secret:
        print("wrong, higher")
    if guess > secret:
        print("wrong, lower")
    guess = int(input("Try again: "))
print("congrats")