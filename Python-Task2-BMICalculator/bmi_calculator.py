"""
BMI Calculator
Oasis Infobyte SIP - Python Programming Track - Task 2 (Beginner Tier)

Author: Abhinav Raj

This program calculates a user's Body Mass Index (BMI) from their
weight (kg) and height (m), then classifies the result into a
standard health category.
"""


def get_positive_float(prompt):
    """
    Repeatedly asks the user for input until a valid positive
    number is entered. Handles non-numeric and negative input.
    """
    while True:
        raw_value = input(prompt)
        try:
            value = float(raw_value)
            if value <= 0:
                print("Error: Please enter a positive number greater than 0.\n")
                continue
            return value
        except ValueError:
            print("Error: That's not a valid number. Please try again.\n")


def calculate_bmi(weight_kg, height_m):
    """Calculates BMI using the formula: weight (kg) / height (m) ** 2"""
    return weight_kg / (height_m ** 2)


def classify_bmi(bmi):
    """Returns the standard health category for a given BMI value."""
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi <= 24.9:
        return "Normal weight"
    elif 25 <= bmi <= 29.9:
        return "Overweight"
    else:
        return "Obese"


def main():
    print("=" * 40)
    print("        BMI CALCULATOR")
    print("=" * 40)

    while True:
        weight = get_positive_float("Enter your weight in kilograms (kg): ")
        height = get_positive_float("Enter your height in meters (m): ")

        bmi = calculate_bmi(weight, height)
        category = classify_bmi(bmi)

        print("\n--- Result ---")
        print(f"Your BMI is: {bmi:.2f}")
        print(f"Category: {category}")
        print("-" * 20)

        again = input("\nWould you like to calculate again? (y/n): ").strip().lower()
        if again != "y":
            print("\nThank you for using the BMI Calculator. Stay healthy!")
            break
        print()


if __name__ == "__main__":
    main()