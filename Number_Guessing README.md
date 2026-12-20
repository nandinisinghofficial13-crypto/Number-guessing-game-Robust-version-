# Number Guessing Game

A simple command-line number guessing game written in Python. The computer picks a secret number between 1 and 100, and you have **5 attempts** to guess it. After every guess, the game tells you whether your guess was too high or too low.

## Description

When the program starts, it chooses a random integer from 1 to 100 using Python's `random` module. You then type your guesses one at a time. If you guess correctly within 5 attempts, you win. If you run out of attempts, the game ends and reveals the secret number.

## Features

- Random secret number between 1 and 100 on every run
- Maximum of 5 attempts per game
- Hints after each guess: **"Too High!"** or **"Too Low!"**
- Input validation: if you type something that is not a whole number (for example `abc`), the game shows "Enter a valid number!" and **does not use up an attempt**
- "You win!" message when the guess is correct
- "Game Over!" message that reveals the secret number when all attempts are used

## Requirements

- Python 3.x
- No external libraries needed (only the built-in `random` module is used)

## How to Run

1. Make sure Python 3 is installed. Check with:
   ```bash
   python --version
   ```
2. Download or clone this repository and open a terminal in the project folder.
3. Run the program:
   ```bash
   python "NUMBER GESSING GAME.py"
   ```
   (Use `python3` instead of `python` if that is how Python is set up on your system. Adjust the file name if you have renamed the file.)
4. Type a number when prompted and press **Enter**. Keep guessing until you win or run out of attempts.

## Example Run

```
Guess a number (1-100): 50
Too High!
Guess a number (1-100): abc
Enter a valid number!
Guess a number (1-100): 25
Too Low!
Guess a number (1-100): 37
You win!
```

If you do not guess the number in 5 attempts:

```
Game Over! The number was 62
```

## Project Structure

```
.
├── NUMBER GESSING GAME.py   # Source code
└── README.md                # Project documentation
```

## How It Works

1. `random.randint(1, 100)` selects the secret number.
2. A `while` loop runs while fewer than 5 attempts have been used.
3. `int(input(...))` reads the guess inside a `try/except` block, so invalid text is caught without crashing the program.
4. Each valid guess increases the attempt counter and is compared with the secret number to print a hint, or "You win!" and exit the loop.
5. After the loop, if the last guess was wrong and all 5 attempts are used, the game prints "Game Over!" with the secret number.

## Known Limitations

- Numbers outside the range 1 to 100 (for example `500` or `-3`) are accepted as valid guesses and count as an attempt.
- The game ends after one round; you need to run the program again to play again.

## Possible Improvements

- Reject guesses outside 1 to 100 without using an attempt
- Add a "play again" option
- Let the player choose the difficulty (range and number of attempts)
