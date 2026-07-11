# Hangman Game in Python

## Introduction

Hangman is a classic word guessing game where the player tries to discover a hidden word by guessing one letter at a time. The player has a limited number of incorrect guesses. Each correct letter reveals its position in the hidden word, while each incorrect guess reduces the remaining attempts. The game ends when the player either guesses the complete word or runs out of attempts.

This project is developed using Python and is completely console-based. It is designed to help beginners understand important Python programming concepts by building an interactive game.

---

# Project Overview

The Hangman Game is a simple rule-based game that randomly selects a word from a predefined collection. The player must guess the word by entering one letter at a time.

To make the game more interesting, the project includes features such as categories, hints, input validation, score tracking, and the option to play multiple rounds.

The project demonstrates how different Python concepts can be combined to create an engaging command-line application.

---

# Objectives

The main objectives of this project are:

* Develop a text-based Hangman game using Python.
* Practice logical thinking and problem-solving.
* Learn how to work with loops and conditional statements.
* Understand how to use lists, dictionaries, and strings.
* Create an interactive application that accepts user input.
* Build a project that can be expanded with more advanced features in the future.

---

# Features

The game includes the following features:

* Randomly selects a word for each game.
* Uses predefined words stored in the program.
* Displays the hidden word using underscores.
* Allows the player to guess one letter at a time.
* Limits the player to six incorrect guesses.
* Prevents duplicate letter entries.
* Validates user input to accept only a single alphabet.
* Displays the letters guessed so far.
* Provides hints to help the player.
* Groups words into categories such as Programming, Animals, Fruits, and Technology.
* Allows the player to play multiple rounds without restarting the program.
* Displays a winning or losing message at the end of the game.

---

# How the Game Works

The game follows a simple sequence of steps:

1. The program starts and welcomes the player.
2. A random word is selected from a predefined list.
3. The player sees blank spaces representing each letter of the hidden word.
4. The player enters one letter at a time.
5. If the guessed letter exists in the word, all matching positions are revealed.
6. If the guessed letter is incorrect, one attempt is deducted.
7. The game continues until:

   * the player guesses the complete word, or
   * all attempts are used.
8. At the end of the game, the correct word is displayed, and the player is asked whether they want to play again.

---

# Python Concepts Used

This project demonstrates several important Python concepts.

## Random Module

The `random` module is used to select a random word from the predefined list, making each game different.

## Variables

Variables are used to store important information such as:

* Secret word
* Player guesses
* Remaining lives
* Score
* Guessed letters

## Lists

Lists are used to:

* Store the available words.
* Keep track of guessed letters.
* Display the hidden word with correctly guessed letters.

## Dictionaries

A dictionary can be used to store words along with their categories and hints, making the game easier to organize and expand.

## Strings

Strings are used for comparing the player's input with the hidden word and displaying messages.

## Loops

A `while` loop keeps the game running until the player wins or loses.

A `for` loop checks every character in the secret word to reveal correctly guessed letters.

## Conditional Statements

The game uses `if`, `elif`, and `else` statements to decide whether a guessed letter is correct, incorrect, repeated, or invalid.

## Functions

Functions help organize the program into smaller, reusable sections, making the code cleaner and easier to understand.

---

# Game Rules

* The player must guess one letter at a time.
* Only alphabetic characters are accepted.
* Each incorrect guess reduces the remaining attempts.
* Correct guesses reveal all matching letters in the word.
* Duplicate guesses are not counted again.
* The player wins by guessing the complete word before running out of attempts.

---

# Example Gameplay

```text
---------------------------------------
Welcome to Hangman Game
---------------------------------------

Category : Programming
Hint : A popular programming language

Word : _ _ _ _ _ _

Guess a letter : p

Correct!

Word : p _ _ _ _ _

Guess a letter : x

Incorrect!

Remaining Attempts : 5

Guess a letter : y

Correct!

Word : p y _ _ _ _

...

Congratulations!
You guessed the word: PYTHON
```

---

# Project Structure

```text
Hangman-Game/
│
├── hangman.py        # Main game program
├── README.md         # Project documentation
└── LICENSE           # License file (optional)
```

---

# Advantages

* Easy to understand for beginners.
* Demonstrates multiple Python concepts in a single project.
* Improves logical thinking and problem-solving skills.
* Interactive and engaging command-line application.
* Can be extended with many additional features.

---

# Limitations

* Uses predefined words only.
* Runs only in the command-line interface.
* Does not include graphics or animations.
* Does not save player progress between sessions.

---

# Future Improvements

This project can be expanded with many additional features, such as:

* Difficulty levels (Easy, Medium, Hard)
* ASCII Hangman drawing
* Score system
* High-score tracking using file handling
* Countdown timer for each guess
* Multiple categories
* Graphical User Interface using Tkinter
* Web version using Streamlit
* Sound effects
* Multiplayer mode
* Online word database
* Artificial Intelligence-based word suggestions

---

# Learning Outcomes

After completing this project, you will understand how to:

* Build an interactive console application.
* Use loops to control program execution.
* Apply conditional statements for decision-making.
* Work with lists, dictionaries, and strings.
* Generate random values using Python.
* Validate user input.
* Organize code using functions.
* Design a complete beginner-level game using Python.

---

# Conclusion

The Hangman Game is an excellent beginner project that combines several fundamental Python concepts into a single interactive application. It demonstrates how user input, loops, conditions, functions, and data structures can work together to create a complete game.

Although the game is simple, it provides a strong foundation for learning game development and can be enhanced with additional features such as graphical interfaces, scoreboards, multiplayer support, and artificial intelligence. It is a valuable project for students who want to strengthen their programming skills while building something practical and enjoyable.

---

# License

This project is created for educational and learning purposes. You are free to modify and improve it for personal or academic use.

---

# Author

**Sweta Chauhan**
# Hangman_gametask
repository for hangman game
