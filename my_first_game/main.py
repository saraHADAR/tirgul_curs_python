import random


def get_user_guess() -> int:
    """
    Prompts the user to enter a guess and returns it as an integer.

    :return: The user's guess
    :rtype: int
    """
    guess: int = int(input("Enter your guess: "))
    return guess


def generate_number() -> int:
    """
    Generates a random integer between 1 and 10.

    :return: The secret number
    :rtype: int
    """
    return random.randint(1, 10)


def play_game() -> None:
    """
    Runs the number guessing game until the user guesses correctly.
    Provides feedback if the guess is too high or too low.
    """
    secret_number: int = generate_number()
    guess: int = 0

    while guess != secret_number:
        guess = get_user_guess()

        if guess > secret_number:
            print("Too high")
        elif guess < secret_number:
            print("Too low")
        else:
            print("Correct! 🎉")


if __name__ == "__main__":
    play_game()
