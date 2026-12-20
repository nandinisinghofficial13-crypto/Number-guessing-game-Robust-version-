
import random

secret = random.randint(1, 100)
attempts = 0

while attempts < 5:
    try:
        guess = int(input("Guess a number (1-100): "))
    except ValueError:
        print("Enter a valid number!")
        continue

    attempts += 1

    if guess > secret:
        print("Too High!")

    elif guess < secret:
        print("Too Low!")

    else:
        print("You win!")
        break

if guess != secret and attempts == 5:
    print("Game Over! The number was", secret)
