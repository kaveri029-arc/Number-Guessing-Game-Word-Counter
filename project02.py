
import random
import string


def number_guessing_game():
    print("\n--- Number Guessing Game ---")
    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 7

    while attempts < max_attempts:
        try:
            guess = int(input("Guess a number (1-100): "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if guess < 1 or guess > 100:
            print("Enter a number between 1 and 100.")
            continue

        attempts += 1

        if guess == secret_number:
            score = 100 - (attempts - 1) * 10
            print("Correct! You won!")
            print("Attempts:", attempts)
            print("Your score:", score)
            return
        elif guess < secret_number:
            print("Too low! Try again.")
        else:
            print("Too high! Try again.")

    print("Game over!")
    print("The correct number was:", secret_number)


def word_counter():
    print("\n--- Word Counter ---")
    filename = input("Enter text file name (example: sample.txt): ")

    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()

        words = text.lower().translate(
            str.maketrans("", "", string.punctuation)
        ).split()

        frequency = {}

        for word in words:
            frequency[word] = frequency.get(word, 0) + 1

        print("\nTotal words:", len(words))
        print("\nWord Frequency:")

        for word, count in frequency.items():
            print(word, ":", count)

    except FileNotFoundError:
        print("File not found! Please check the file name.")


def main():
    while True:
        print("\n===== MAIN MENU =====")
        print("1. Number Guessing Game")
        print("2. Word Counter")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            number_guessing_game()
        elif choice == "2":
            word_counter()
        elif choice == "3":
            print("Thank you for using the program!")
            break
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
