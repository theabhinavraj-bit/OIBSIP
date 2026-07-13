# Random Password Generator

**Oasis Infobyte SIP — Python Programming Track — Task 3 (Beginner Tier)**

## Objective
A Python command-line tool that generates strong, random passwords based on
user-defined criteria such as length and character types.

## Tech Stack
- Python 3 (built-in `random` and `string` modules — no external libraries)

## Features
- Prompts the user to specify the desired password length (minimum 8
  characters enforced)
- Prompts the user to choose which character types to include:
  uppercase letters, lowercase letters, numbers, symbols
- Requires at least 2 character types to be selected
- Generates and displays a password matching all specified criteria
- Validates input: rejects invalid lengths and re-prompts if fewer than
  2 character types are chosen
- Option to generate another password without restarting the program

## How to Run
1. Make sure Python 3 is installed on your system.
2. Open a terminal in this folder.
3. Run: