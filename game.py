import random

number = random.randint(1, 10)

guess = int(input("Guess number 1-10: "))

if guess == number:
    print("You win!")
else:
    print("You lose. Number was", number)