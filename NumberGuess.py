import random

score = 0

while True:
    random_num = random.randint(1, 20)
    attempts_left = 5

    print("\n=== Number Guessing Game ===")
    print("I am thinking of a number between 1 and 20.")
    print(f"You have {attempts_left} attempts.")

    while attempts_left > 0:
        try:
            guess = int(input("\nEnter your guess: "))

            if guess < 1 or guess > 20:
                print("Please enter a number between 1 and 20.")
                continue

            if guess == random_num:
                print("🎉 Congratulations! You guessed it!")
                score += attempts_left
                break

            difference = abs(guess - random_num)

            if difference <= 2:
                print("🔥 Very close!")
            elif difference <= 5:
                print("🙂 Close.")
            else:
                print("❄️ Far away.")

            if guess > random_num:
                print("Too high.")
            else:
                print("Too low.")

            attempts_left -= 1
            print(f"Attempts remaining: {attempts_left}")

        except ValueError:
            print("Please enter a valid integer.")

    else:
        print(f"\n😢 Game Over! The number was {random_num}.")

    print(f"🏆 Current Score: {score}")

    play_again = input("\nDo you want to play again? (yes/no): ").lower()

    if play_again not in ("yes", "y"):
        print(f"\nFinal Score: {score}")
        print("Thanks for playing!")
        break
      
    