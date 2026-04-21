import random

def play_game():
    print("\n=== Number Guessing Game ===")

    print("Choose difficulty:")
    print("1. Easy (1–50, 10 attempts)")
    print("2. Medium (1–100, 7 attempts)")
    print("3. Hard (1–200, 5 attempts)")

    choice = input("Enter choice (1/2/3): ")

    if choice == '1':
        max_range = 50
        attempts = 10
    elif choice == '2':
        max_range = 100
        attempts = 7
    elif choice == '3':
        max_range = 200
        attempts = 5
    else:
        print("Invalid choice! Defaulting to Medium.")
        max_range = 100
        attempts = 7

    number = random.randint(1, max_range)

    while attempts > 0:
        try:
            guess = int(input(f"\nEnter your guess (1-{max_range}): "))
        except ValueError:
            print("Please enter a valid number!")
            continue

        if guess > number:
            print("Too high!")
        elif guess < number:
            print("Too low!")
        else:
            print("🎉 Correct! You guessed the number!")
            return

        attempts -= 1
        print("Attempts left:", attempts)

    print("\nGame Over! The number was:", number)


# Main loop
while True:
    play_game()
    again = input("\nDo you want to play again? (yes/no): ").lower()
    if again != "yes":
        print("Thanks for playing!")
        break