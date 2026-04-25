import random

# Generate random number between 1 and 100
secret_number = random.randint(1, 100)

print(" Welcome to Number Guessing Game!")
print("Guess a number between 1 and 100")

while True:
    try:
        guess = int(input("Enter your guess: "))

        # Check range
        if guess < 1 or guess > 100:
            print(" Please enter number between 1 and 100")
            continue

        # Conditions
        if guess == secret_number:
            print("Congratulations! You guessed the correct number!")
            break
        elif guess < secret_number:
            print(" Too low! Try again.")
        else:
            print(" Too high! Try again.")

    except ValueError:
        print("Invalid input! Please enter a number.")