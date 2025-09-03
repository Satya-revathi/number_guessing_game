import random
def number_guessing_game():
    print("Welcome to the Number Guessing Game!")
    secret_number = random.randint(1,100)
    max_attempts = 7
    for attempt in range(1,max_attempts+1):
        try:
            guess = int(input(f"Attempt{attempt}/{max_attempts}-Enter your guess(1-100):"))
        except ValueError:
            print("Please enter a valid number.")
            continue
        if guess == secret_number:
            print(f"Congratulations! You guessed the number {secret_number} in {attempt} attempts.")
            break
        elif guess<secret_number:
            print("Too low! Try again.")
        else:
            print("Too high! Try again.")
    else:
        print(f"Game over! The correct number was {secret_number}.")

number_guessing_game()