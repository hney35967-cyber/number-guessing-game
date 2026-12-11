import random


def play_number_guessing_game():
    secret_number = random.randint(1, 100)
    attempts = 0

    print("=== Welcome to the Number Guessing Game ===")
    print("I have selected a number between 1 and 100. Can you guess it?")

    while True:
        user_input = input("\nEnter your guess (1-100): ").strip()

        # Handle non-numeric input gracefully
        if not user_input.lstrip("-").isdigit():
            print("Invalid input! Please enter a whole number.")
            continue

        guess = int(user_input)
        attempts += 1

        if guess < 1 or guess > 100:
            print("Out of range! Please guess a number between 1 and 100.")
        elif guess > secret_number:
            print("Too High!")
        elif guess < secret_number:
            print("Too Low!")
        else:
            print(f"Congratulations! You guessed the correct number ({secret_number}).")
            print(f"Total attempts taken: {attempts}")
            break


if __name__ == "__main__":
    play_number_guessing_game()
