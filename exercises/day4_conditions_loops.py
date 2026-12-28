"""
Day 4 Exercises: Conditional Statements and Loops

Challenge #62: ML Summer School 2026 (Amazon)
Domain 1 - AI & Data Intelligence | Week 1

How to run:
    python exercises/day4_conditions_loops.py

Exercises included:
    1. Check whether a number is positive, negative, or zero.
    2. Check whether a number is even or odd.
    3. Find the largest of three numbers.
    4. Calculate the sum of numbers from 1 to N.
    5. Print a multiplication table.
"""


def get_int(prompt):
    """Safely read an integer from the user."""
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Invalid input. Please enter a whole number (integer).")


def get_float(prompt):
    """Safely read a float from the user."""
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def exercise_1_sign_check():
    """
    Exercise 1: Positive, Negative, or Zero
    ---------------------------------------
    Problem Statement:
        Read a number from the user and determine whether it is positive,
        negative, or zero.

    Sample Input:
        Enter a number: -12.5
    Sample Output:
        -12.5 is a NEGATIVE number.
    """
    print("\n--- Exercise 1: Positive, Negative, or Zero ---")
    number = get_float("Enter a number: ")

    if number > 0:
        print(f"{number} is a POSITIVE number.")
    elif number < 0:
        print(f"{number} is a NEGATIVE number.")
    else:
        print("The number is ZERO.")


def exercise_2_even_or_odd():
    """
    Exercise 2: Even or Odd Number
    ------------------------------
    Problem Statement:
        Read an integer and check whether it is even or odd using the modulus
        operator (%).

    Sample Input:
        Enter an integer: 17
    Sample Output:
        17 is an ODD number.
    """
    print("\n--- Exercise 2: Even or Odd ---")
    number = get_int("Enter an integer: ")

    # An integer is even when dividing by 2 leaves a remainder of 0.
    if number % 2 == 0:
        print(f"{number} is an EVEN number.")
    else:
        print(f"{number} is an ODD number.")


def exercise_3_largest_of_three():
    """
    Exercise 3: Largest of Three Numbers
    ------------------------------------
    Problem Statement:
        Read three numbers and find the largest using conditional statements.

    Sample Input:
        Enter first number: 14
        Enter second number: 29
        Enter third number: 21
    Sample Output:
        The largest number is: 29.0
    """
    print("\n--- Exercise 3: Largest of Three Numbers ---")
    num1 = get_float("Enter first number: ")
    num2 = get_float("Enter second number: ")
    num3 = get_float("Enter third number: ")

    if num1 >= num2 and num1 >= num3:
        largest = num1
    elif num2 >= num1 and num2 >= num3:
        largest = num2
    else:
        largest = num3

    print(f"The largest number is: {largest}")


def exercise_4_sum_1_to_n():
    """
    Exercise 4: Sum of Numbers from 1 to N
    --------------------------------------
    Problem Statement:
        Read a positive integer N and calculate the sum 1 + 2 + ... + N using
        a for loop.

    Sample Input:
        Enter a positive integer N: 10
    Sample Output:
        Sum of numbers from 1 to 10 is: 55
    """
    print("\n--- Exercise 4: Sum of Numbers from 1 to N ---")
    n = get_int("Enter a positive integer N: ")

    if n < 1:
        print("Please enter a positive integer greater than or equal to 1.")
        return

    total = 0
    for i in range(1, n + 1):
        total += i

    print(f"Sum of numbers from 1 to {n} is: {total}")


def exercise_5_multiplication_table():
    """
    Exercise 5: Multiplication Table
    --------------------------------
    Problem Statement:
        Read a number and print its multiplication table from 1 to 10 using
        a for loop.

    Sample Input:
        Enter a number for the multiplication table: 5
    Sample Output:
        5 x 1 = 5
        5 x 2 = 10
        ...
        5 x 10 = 50
    """
    print("\n--- Exercise 5: Multiplication Table ---")
    number = get_int("Enter a number for the multiplication table: ")

    print(f"\nMultiplication Table for {number}:")
    for i in range(1, 11):
        print(f"{number} x {i:2d} = {number * i}")


def main():
    """Display a beginner-friendly menu to run one or all Day 4 exercises."""
    menu = {
        "1": ("Positive, Negative, or Zero", exercise_1_sign_check),
        "2": ("Even or Odd", exercise_2_even_or_odd),
        "3": ("Largest of Three Numbers", exercise_3_largest_of_three),
        "4": ("Sum of Numbers from 1 to N", exercise_4_sum_1_to_n),
        "5": ("Multiplication Table", exercise_5_multiplication_table),
    }

    while True:
        print("\n" + "=" * 60)
        print("  WEEK 1 - DAY 4: CONDITIONAL AND LOOP EXERCISES")
        print("=" * 60)
        for key, (label, _) in menu.items():
            print(f"  {key}. {label}")
        print("  A. Run all 5 exercises")
        print("  Q. Quit")
        print("-" * 60)

        choice = input("Choose an option (1-5, A, Q): ").strip().upper()

        if choice == "Q":
            print("Goodbye! Great job practicing Day 4 exercises.")
            break
        if choice == "A":
            for _, func in menu.values():
                func()
        elif choice in menu:
            menu[choice][1]()
        else:
            print("Invalid choice. Please enter 1-5, A, or Q.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram stopped by user.")
