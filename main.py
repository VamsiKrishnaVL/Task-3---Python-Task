import random


def guess_the_number():
    """
    This function runs the Guess the Number game.
    The computer selects a random number between 1 and 100.
    The user keeps guessing until the correct number is found.
    """

    print("\n--- Welcome to Guess the Number Game ---")

    random_number = random.randint(1, 100)
    attempts = 0
    guessed_correctly = False

    while not guessed_correctly:
        try:
            user_guess = int(input("Enter your guess (1-100): "))
            attempts += 1

            if user_guess < random_number:
                print("Too low! Try again.\n")
            elif user_guess > random_number:
                print("Too high! Try again.\n")
            else:
                guessed_correctly = True
                print(f"Congratulations! You guessed it in {attempts} attempts.\n")

        except ValueError:
            print("Invalid input! Please enter a number.\n")


def scramble_word(word):
    """
    This function scrambles the letters of a word.
    Returns the scrambled word.
    """

    word_letters = list(word)
    random.shuffle(word_letters)
    scrambled = ''.join(word_letters)
    return scrambled


def word_scramble_game():
    """
    This function runs the Word Scramble game.
    The user must guess the correct word from a scrambled version.
    """

    print("\n--- Welcome to Word Scramble Game ---")

    words = [
        'python',
        'javascript',
        'java',
        'automation',
        'pytest',
        'guvi',
        'selenium'
    ]

    original_word = random.choice(words)
    scrambled_word = scramble_word(original_word)

    print(f"Unscramble the word: {scrambled_word}")

    attempts_left = 3

    for attempt in range(attempts_left):
        user_guess = input("Your guess: ").strip().lower()

        if user_guess == original_word:
            print("Correct! Well done!\n")
            break

        print("Incorrect guess.")

        remaining = attempts_left - attempt - 1
        if remaining > 0:
            print(f"Attempts left: {remaining}\n")
        else:
            print(f"Sorry! The correct word was '{original_word}'.\n")


def main():
    """
    Main function to select and run games.
    """

    while True:
        print("===== Simple Python Games =====")
        print("1. Guess the Number")
        print("2. Word Scramble")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            guess_the_number()
        elif choice == "2":
            word_scramble_game()
        elif choice == "3":
            print("Thank you for playing. Goodbye!")
            break
        else:
            print("Invalid choice. Please select again.\n")


if __name__ == "__main__":
    main()