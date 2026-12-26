import random

def play_game():
    secret_number = random.randint(1, 100)
    attempts = 0
    print("\nI have selected a number between 1 and 100.")

    while True:
        raw_guess = input("Enter your guess: ").strip()
        try:
            guess = int(raw_guess)
        except ValueError:
            print("Please enter a whole number.")
            continue

        if not 1 <= guess <= 100:
            print("Your guess must be between 1 and 100.")
            continue

        attempts += 1
        if guess < secret_number:
            print("Too low. Try a higher number.")
        elif guess > secret_number:
            print("Too high. Try a lower number.")
        else:
            print(f"Correct! You guessed the number in {attempts} attempts.")
            break
