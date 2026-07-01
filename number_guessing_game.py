import random


def choose_difficulty():
    print("\n========== Select Difficulty ==========")
    print("1. Easy (1 - 50)")
    print("2. Medium (1 - 100)")
    print("3. Hard (1 - 200)")

    while True:
        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            return 50, 10
        elif choice == "2":
            return 100, 8
        elif choice == "3":
            return 200, 6
        else:
            print("Invalid choice! Please select 1, 2, or 3.")


def play_game():
    limit, attempts = choose_difficulty()

    secret_number = random.randint(1, limit)

    score = 100

    print(f"\nGuess the number between 1 and {limit}")
    print(f"You have {attempts} attempts.\n")

    while attempts > 0:
        try:
            guess = int(input("Enter your guess: "))

            if guess < 1 or guess > limit:
                print(f"Please enter a number between 1 and {limit}.\n")
                continue

            if guess < secret_number:
                print("📉 Too Low!\n")
                score -= 10

            elif guess > secret_number:
                print("📈 Too High!\n")
                score -= 10

            else:
                print("\n🎉 Congratulations!")
                print("✅ You guessed the correct number.")
                print(f"🏆 Your Score: {score}")
                return

            attempts -= 1
            print(f"❤️ Remaining Attempts: {attempts}\n")

        except ValueError:
            print("❌ Please enter a valid numeric value.\n")

    print("\n❌ Game Over!")
    print(f"🎯 The correct number was: {secret_number}")


def main():
    print("======================================")
    print("      🎮 NUMBER GUESSING GAME")
    print("======================================")

    while True:
        play_game()

        again = input("\nDo you want to play again? (yes/no): ").strip().lower()

        if again != "yes":
            print("\n🙏 Thank you for playing!")
            print("👋 Have a great day!")
            break


if __name__ == "__main__":
    main()