"""
Random Password Generator
Oasis Infobyte SIP - Python Programming Track - Task 3 (Beginner Tier)

Author: Abhinav Raj

This program generates strong, random passwords based on
user-defined criteria: length and which character types to include.
"""

import random
import string


def get_password_length():
    """Prompts the user for password length, enforcing a minimum of 8."""
    while True:
        raw_value = input("Enter desired password length (minimum 8): ")
        try:
            length = int(raw_value)
            if length < 8:
                print("Error: Password length must be at least 8 characters.\n")
                continue
            return length
        except ValueError:
            print("Error: Please enter a valid whole number.\n")


def get_character_types():
    """
    Asks the user which character types to include.
    Requires at least 2 types to be selected.
    """
    print("\nWhich character types would you like to include?")
    print("(Answer y/n for each)")

    while True:
        use_upper = input("Include uppercase letters (A-Z)? (y/n): ").strip().lower() == "y"
        use_lower = input("Include lowercase letters (a-z)? (y/n): ").strip().lower() == "y"
        use_digits = input("Include numbers (0-9)? (y/n): ").strip().lower() == "y"
        use_symbols = input("Include symbols (!@#$%^&*)? (y/n): ").strip().lower() == "y"

        selected_count = sum([use_upper, use_lower, use_digits, use_symbols])

        if selected_count < 2:
            print("\nError: Please select at least 2 character types.\n")
            continue

        return use_upper, use_lower, use_digits, use_symbols


def build_character_pool(use_upper, use_lower, use_digits, use_symbols):
    """Builds the pool of characters to choose from based on selections."""
    pool = ""
    if use_upper:
        pool += string.ascii_uppercase
    if use_lower:
        pool += string.ascii_lowercase
    if use_digits:
        pool += string.digits
    if use_symbols:
        pool += "!@#$%^&*()-_=+"
    return pool


def generate_password(length, character_pool):
    """Generates a random password of the given length from the character pool."""
    return "".join(random.choice(character_pool) for _ in range(length))


def main():
    print("=" * 40)
    print("     RANDOM PASSWORD GENERATOR")
    print("=" * 40)

    while True:
        length = get_password_length()
        use_upper, use_lower, use_digits, use_symbols = get_character_types()
        character_pool = build_character_pool(use_upper, use_lower, use_digits, use_symbols)

        password = generate_password(length, character_pool)

        print("\n--- Generated Password ---")
        print(password)
        print("-" * 30)

        again = input("\nWould you like to generate another password? (y/n): ").strip().lower()
        if again != "y":
            print("\nThank you for using the Password Generator. Stay secure!")
            break
        print()


if __name__ == "__main__":
    main()