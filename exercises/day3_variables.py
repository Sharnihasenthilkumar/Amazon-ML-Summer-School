"""
Day 3 Exercises: Variables, Data Types, Type Conversion, Input/Output,
and Arithmetic Operators

Challenge #62: ML Summer School 2026 (Amazon)
Domain 1 - AI & Data Intelligence | Week 1

How to run:
    python exercises/day3_variables.py

Covers:
    1. Variables and basic data types (int, float, str, bool)
    2. input() and print() with formatted strings (f-strings)
    3. Type conversion (str -> int, str -> float, float -> int, etc.)
    4. Arithmetic operators (+, -, *, /, //, %, **)
"""


def get_int(prompt):
    """Safely read an integer from the user."""
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Invalid input. Please enter a whole number (integer).")


def get_float(prompt):
    """Safely read a decimal number from the user."""
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def exercise_1_student_profile():
    """
    Exercise 1: Variables and Data Types
    ------------------------------------
    Problem Statement:
        Store a student's name (str), age (int), CGPA (float), and enrollment
        status (bool) in variables. Print each value alongside its data type.

    Sample Output:
        Name        : Alex Kumar | Type: <class 'str'>
        Age         : 19 | Type: <class 'int'>
        CGPA        : 8.6 | Type: <class 'float'>
        Is Enrolled : True | Type: <class 'bool'>
    """
    print("\n--- Exercise 1: Variables and Basic Data Types ---")
    student_name = "Alex Kumar"  # str (text)
    age = 19                     # int (whole number)
    cgpa = 8.6                   # float (decimal number)
    is_enrolled = True           # bool (True or False)

    print(f"Name        : {student_name} | Type: {type(student_name)}")
    print(f"Age         : {age} | Type: {type(age)}")
    print(f"CGPA        : {cgpa} | Type: {type(cgpa)}")
    print(f"Is Enrolled : {is_enrolled} | Type: {type(is_enrolled)}")


def exercise_2_user_introduction():
    """
    Exercise 2: input(), print(), and Type Conversion
    -------------------------------------------------
    Problem Statement:
        Ask the user for their name, birth year, and study hours per day.
        Convert the numeric inputs from str to int/float, calculate their
        approximate age in 2026 and weekly study hours, and print a summary.

    Sample Input:
        Enter your name: Priya
        Enter your birth year (e.g., 2007): 2007
        Average study hours per day: 2.5

    Sample Output:
        Hello, Priya!
        Approximate age in 2026 : 19 years
        Estimated weekly study  : 17.5 hours
    """
    print("\n--- Exercise 2: Input, Output, and Type Conversion ---")
    name = input("Enter your name: ").strip() or "Student"
    birth_year_text = input("Enter your birth year (e.g., 2007): ").strip()

    # input() always returns a string (str), so convert to int/float before math.
    try:
        birth_year = int(birth_year_text)
    except ValueError:
        print("Invalid birth year entered; using 2007 as a fallback.")
        birth_year = 2007

    hours_per_day = get_float("Average study hours per day: ")

    current_year = 2026
    approx_age = current_year - birth_year
    weekly_hours = hours_per_day * 7

    print(f"\nHello, {name}!")
    print(f"Approximate age in {current_year} : {approx_age} years")
    print(f"Estimated weekly study  : {weekly_hours:.1f} hours")


def exercise_3_type_conversion_demo():
    """
    Exercise 3: Explicit Type Conversion
    ------------------------------------
    Problem Statement:
        Demonstrate converting values between str, int, float, and bool.

    Sample Output:
        String '25' + 5 (after int())   : 30
        Float 9.8 converted to int()    : 9
        Integer 10 converted to float() : 10.0
        Integer 0 converted to bool()   : False
        Integer 1 converted to bool()   : True
        Number 2026 converted to str()  : '2026' (type: <class 'str'>)
    """
    print("\n--- Exercise 3: Type Conversion Demonstration ---")
    text_number = "25"
    converted_int = int(text_number)
    print(f"String '{text_number}' + 5 (after int())   : {converted_int + 5}")

    decimal_value = 9.8
    print(f"Float {decimal_value} converted to int()    : {int(decimal_value)}")

    whole_number = 10
    print(f"Integer {whole_number} converted to float() : {float(whole_number)}")

    print(f"Integer 0 converted to bool()   : {bool(0)}")
    print(f"Integer 1 converted to bool()   : {bool(1)}")

    year_text = str(2026)
    print(f"Number 2026 converted to str()  : '{year_text}' (type: {type(year_text)})")


def exercise_4_arithmetic_calculator():
    """
    Exercise 4: Arithmetic Operators
    --------------------------------
    Problem Statement:
        Read two numbers from the user and display the results of all seven
        core Python arithmetic operators: +, -, *, /, //, %, and **.

    Sample Input:
        Enter the first number (a): 10
        Enter the second number (b): 3

    Sample Output:
        Addition (a + b)        : 13
        Subtraction (a - b)     : 7
        Multiplication (a * b)  : 30
        Division (a / b)        : 3.33
        Floor Division (a // b) : 3
        Modulus (a % b)         : 1
        Exponent (a ** b)       : 1000
    """
    print("\n--- Exercise 4: Arithmetic Operators ---")
    num_a = get_int("Enter the first number (a): ")
    num_b = get_int("Enter the second number (b): ")

    print(f"\nAddition (a + b)        : {num_a + num_b}")
    print(f"Subtraction (a - b)     : {num_a - num_b}")
    print(f"Multiplication (a * b)  : {num_a * num_b}")

    # Prevent division-by-zero errors.
    if num_b != 0:
        print(f"Division (a / b)        : {num_a / num_b:.2f}")
        print(f"Floor Division (a // b) : {num_a // num_b}")
        print(f"Modulus (a % b)         : {num_a % num_b}")
    else:
        print("Division / Floor Division / Modulus : Cannot divide by zero.")

    print(f"Exponent (a ** b)       : {num_a ** num_b}")


def exercise_5_rectangle_area_and_marks():
    """
    Exercise 5: Mini Applied Problem (Area & Average)
    -------------------------------------------------
    Problem Statement:
        Calculate the total and average of three test scores and check whether
        the student passed (average >= 40.0) using a Boolean variable.

    Sample Input:
        Enter score 1: 78
        Enter score 2: 85
        Enter score 3: 92

    Sample Output:
        Total Marks : 255.0
        Average     : 85.00
        Passed?     : True
    """
    print("\n--- Exercise 5: Total, Average, and Boolean Check ---")
    score_1 = get_float("Enter score 1: ")
    score_2 = get_float("Enter score 2: ")
    score_3 = get_float("Enter score 3: ")

    total_marks = score_1 + score_2 + score_3
    average_marks = total_marks / 3
    has_passed = average_marks >= 40.0

    print(f"\nTotal Marks : {total_marks:.1f}")
    print(f"Average     : {average_marks:.2f}")
    print(f"Passed?     : {has_passed}")


def main():
    """Run all five Day 3 exercises sequentially."""
    print("=" * 60)
    print("  WEEK 1 - DAY 3: VARIABLES, DATA TYPES & INPUT/OUTPUT")
    print("=" * 60)

    exercise_1_student_profile()
    exercise_2_user_introduction()
    exercise_3_type_conversion_demo()
    exercise_4_arithmetic_calculator()
    exercise_5_rectangle_area_and_marks()

    print("\n" + "=" * 60)
    print("  All Day 3 exercises completed!")
    print("=" * 60)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram stopped by user.")
