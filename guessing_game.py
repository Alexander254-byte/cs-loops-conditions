# CS Control Flow: Loops and Conditions
import random

print("=== Number Guessing Game ===")
secret_number = random.randint(1, 10)
guess_count = 0
max_guesses = 3

# While loop with condition
while guess_count < max_guesses:
    guess = input(f"Guess {guess_count + 1}/{max_guesses} (1-10): ")
    guess_count += 1
    guess_num = int(guess)
    
    # If/else conditions
    if guess_num == secret_number:
        print(f"🎉 Win! Found {secret_number} in {guess_count} tries!")
        break  # Exit loop early
    elif guess_num < secret_number:
        print("Too low! Try higher.")
    else:
        print("Too high! Try lower.")
    
    # Loop condition check
    if guess_count == max_guesses:
        print(f"💀 Game over! Secret was {secret_number}")

print("Play again? New game starts fresh!")