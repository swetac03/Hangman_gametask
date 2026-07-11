import random

# Words with categories and hints
word_data = {
    "python": ("Programming", "A popular programming language"),
    "computer": ("Technology", "An electronic machine"),
    "keyboard": ("Technology", "Used to type on a computer"),
    "elephant": ("Animal", "The largest land animal"),
    "banana": ("Fruit", "A long yellow fruit")
}

print("=" * 55)
print("           WELCOME TO HANGMAN GAME")
print("=" * 55)

name = input("Enter your name: ").title()
print(f"\nHello {name}! Let's play Hangman.")
print("You have 6 lives to guess the word.\n")

while True:

    # Random word
    secret_word = random.choice(list(word_data.keys()))
    category, hint = word_data[secret_word]

    guessed_word = ["_"] * len(secret_word)
    guessed_letters = []

    lives = 6

    print("-" * 55)
    print("Category :", category)
    print("Hint     :", hint)
    print("-" * 55)

    while lives > 0 and "_" in guessed_word:

        print("\nWord :", " ".join(guessed_word))
        print("Guessed Letters :", " ".join(guessed_letters) if guessed_letters else "None")
        print("Lives Remaining :", "❤️" * lives)

        guess = input("\nEnter a letter: ").lower().strip()

        # Input Validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabet letter.")
            continue

        # Already guessed
        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        # Correct Guess
        if guess in secret_word:
            print("Correct!")

            for i in range(len(secret_word)):
                if secret_word[i] == guess:
                    guessed_word[i] = guess

        # Wrong Guess
        else:
            lives -= 1
            print("Wrong Guess!")

    print("\n" + "=" * 55)

    if "_" not in guessed_word:
        print(f"Congratulations {name}! 🎉")
        print("You guessed the word:", secret_word.upper())
    else:
        print("Game Over!")
        print("The correct word was:", secret_word.upper())

    print("=" * 55)

    play_again = input("\nDo you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        print(f"\nThank you for playing, {name}! Have a great day.")
        break