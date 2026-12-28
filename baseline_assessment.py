"""
Challenge #62: ML Summer School 2026 (Amazon)
Domain 1 - AI & Data Intelligence | Week 1 Baseline Assessment

A beginner-friendly command-line assessment covering:
1. Python Programming Basics (3 questions)
2. Variables and Data Types (3 questions)
3. Conditions and Loops (3 questions)
4. Logical Thinking (3 questions)
5. Basic Data Literacy and Datasets (3 questions)

Results are saved automatically to results/baseline_result.json ONLY after
you complete all 15 questions.
"""

from datetime import datetime
import json
from pathlib import Path

# Path where the student's actual assessment results will be saved.
BASE_DIR = Path(__file__).resolve().parent
RESULTS_PATH = BASE_DIR / "results" / "baseline_result.json"

# 15 multiple-choice questions divided equally across 5 sections.
QUESTIONS = [
    # --- Section 1: Python Programming Basics ---
    {
        "number": 1,
        "section": "Python Programming Basics",
        "difficulty": "Easy",
        "question": "Which built-in function is used to display output on the screen in Python?",
        "options": {
            "A": "echo()",
            "B": "print()",
            "C": "display()",
            "D": "output()",
        },
        "correct_answer": "B",
        "explanation": (
            "Python uses print() to display text, numbers, or variable values in the terminal. "
            "echo() is used in shell scripting, while display() and output() are not built-in Python functions."
        ),
    },
    {
        "number": 2,
        "section": "Python Programming Basics",
        "difficulty": "Easy",
        "question": "Which symbol starts a single-line comment in Python?",
        "options": {
            "A": "//",
            "B": "/*",
            "C": "#",
            "D": "--",
        },
        "correct_answer": "C",
        "explanation": (
            "In Python, everything after '#' on a line is ignored by the interpreter and treated as a comment. "
            "'//' and '/*' are used in languages like C/Java/JavaScript, and '--' is used in SQL."
        ),
    },
    {
        "number": 3,
        "section": "Python Programming Basics",
        "difficulty": "Moderate",
        "question": 'What will be printed by the code: print(len("Amazon ML"))?',
        "options": {
            "A": "7",
            "B": "8",
            "C": "9",
            "D": "10",
        },
        "correct_answer": "C",
        "explanation": (
            'len() counts every character in a string, including spaces. '
            '"Amazon" has 6 characters, the space is 1 character, and "ML" has 2 characters: 6 + 1 + 2 = 9.'
        ),
    },
    # --- Section 2: Variables and Data Types ---
    {
        "number": 4,
        "section": "Variables and Data Types",
        "difficulty": "Easy",
        "question": "Which of the following is a valid variable name in Python?",
        "options": {
            "A": "2nd_score",
            "B": "student-name",
            "C": "student_name",
            "D": "class",
        },
        "correct_answer": "C",
        "explanation": (
            "Variable names can contain letters, digits, and underscores, cannot start with a digit, "
            "cannot contain hyphens, and cannot be reserved Python keywords like 'class'. "
            "Therefore, 'student_name' is valid."
        ),
    },
    {
        "number": 5,
        "section": "Variables and Data Types",
        "difficulty": "Easy",
        "question": "What is the data type of the value 3.14 in Python?",
        "options": {
            "A": "int",
            "B": "float",
            "C": "str",
            "D": "bool",
        },
        "correct_answer": "B",
        "explanation": (
            "Numbers with a decimal point are stored as floating-point numbers ('float') in Python. "
            "Whole numbers are 'int', text is 'str', and True/False values are 'bool'."
        ),
    },
    {
        "number": 6,
        "section": "Variables and Data Types",
        "difficulty": "Moderate",
        "question": 'What is the result of the expression int("42") + 8?',
        "options": {
            "A": '"428"',
            "B": "TypeError",
            "C": "50",
            "D": "42",
        },
        "correct_answer": "C",
        "explanation": (
            'int("42") converts the string "42" into the integer 42. '
            "Adding 8 gives 42 + 8 = 50. Without int(), Python would raise a TypeError."
        ),
    },
    # --- Section 3: Conditions and Loops ---
    {
        "number": 7,
        "section": "Conditions and Loops",
        "difficulty": "Easy",
        "question": "Which keyword checks another condition if the previous 'if' condition is False?",
        "options": {
            "A": "elseif",
            "B": "elif",
            "C": "otherwise",
            "D": "case",
        },
        "correct_answer": "B",
        "explanation": (
            "Python uses 'elif' (short for 'else if') to check additional conditions in an if-elif-else chain. "
            "'elseif' is not valid Python syntax."
        ),
    },
    {
        "number": 8,
        "section": "Conditions and Loops",
        "difficulty": "Moderate",
        "question": "How many times will the loop `for i in range(1, 5):` run?",
        "options": {
            "A": "3",
            "B": "4",
            "C": "5",
            "D": "6",
        },
        "correct_answer": "B",
        "explanation": (
            "range(start, stop) includes 'start' and stops BEFORE 'stop'. "
            "So range(1, 5) produces the numbers 1, 2, 3, and 4 — a total of 4 iterations."
        ),
    },
    {
        "number": 9,
        "section": "Conditions and Loops",
        "difficulty": "Moderate",
        "question": "Which keyword immediately stops a loop before all iterations finish?",
        "options": {
            "A": "stop",
            "B": "exit",
            "C": "continue",
            "D": "break",
        },
        "correct_answer": "D",
        "explanation": (
            "'break' exits the loop immediately. "
            "'continue' only skips the rest of the current iteration and moves to the next one."
        ),
    },
    # --- Section 4: Logical Thinking ---
    {
        "number": 10,
        "section": "Logical Thinking",
        "difficulty": "Easy",
        "question": "Find the next number in the pattern: 2, 4, 8, 16, ?",
        "options": {
            "A": "20",
            "B": "24",
            "C": "30",
            "D": "32",
        },
        "correct_answer": "D",
        "explanation": (
            "Each number is multiplied by 2 to get the next number: "
            "2 x 2 = 4, 4 x 2 = 8, 8 x 2 = 16, and 16 x 2 = 32."
        ),
    },
    {
        "number": 11,
        "section": "Logical Thinking",
        "difficulty": "Moderate",
        "question": "If is_rainy = True and has_umbrella = False, what is `is_rainy and not has_umbrella`?",
        "options": {
            "A": "True",
            "B": "False",
            "C": "None",
            "D": "Error",
        },
        "correct_answer": "A",
        "explanation": (
            "First, 'not has_umbrella' flips False to True. "
            "Then 'True and True' evaluates to True (you are caught in the rain without an umbrella)."
        ),
    },
    {
        "number": 12,
        "section": "Logical Thinking",
        "difficulty": "Moderate",
        "question": "Which expression correctly calculates the average of three numbers a, b, and c?",
        "options": {
            "A": "a + b + c / 3",
            "B": "(a + b + c) / 3",
            "C": "a + (b + c) / 3",
            "D": "(a + b + c) * 3",
        },
        "correct_answer": "B",
        "explanation": (
            "Because division has higher precedence than addition, 'a + b + c / 3' divides only c by 3. "
            "Parentheses in '(a + b + c) / 3' ensure all three numbers are added first."
        ),
    },
    # --- Section 5: Basic Data Literacy and Datasets ---
    {
        "number": 13,
        "section": "Basic Data Literacy and Datasets",
        "difficulty": "Easy",
        "question": "In a structured table or CSV dataset, what does each row usually represent?",
        "options": {
            "A": "A column header",
            "B": "A single record or observation",
            "C": "The file format",
            "D": "A Python function",
        },
        "correct_answer": "B",
        "explanation": (
            "In a dataset table, each row represents one record/observation (for example, one student or one order), "
            "while each column represents a feature/attribute (such as age, score, or city)."
        ),
    },
    {
        "number": 14,
        "section": "Basic Data Literacy and Datasets",
        "difficulty": "Easy",
        "question": "Which of the following is an example of categorical data?",
        "options": {
            "A": "Height in centimeters (168.5)",
            "B": "Temperature in Celsius (31.2)",
            "C": "City name (Chennai, Delhi, Mumbai)",
            "D": "Exam score out of 100 (87)",
        },
        "correct_answer": "C",
        "explanation": (
            "Categorical data consists of labels or groups rather than numerical measurements. "
            "City names group records into categories, whereas height, temperature, and exam score are numerical."
        ),
    },
    {
        "number": 15,
        "section": "Basic Data Literacy and Datasets",
        "difficulty": "Moderate",
        "question": "A dataset column contains blank (missing) values. What is the best first step before building an ML model?",
        "options": {
            "A": "Ignore them and never inspect the data",
            "B": "Randomly change every column name",
            "C": "Inspect and handle the missing values (e.g., fill or remove them)",
            "D": "Convert the entire dataset into comments",
        },
        "correct_answer": "C",
        "explanation": (
            "Most machine learning algorithms cannot handle missing values directly, and ignoring them can cause errors "
            "or biased predictions. Always inspect how many values are missing and decide whether to fill (impute) or drop them."
        ),
    },
]

VALID_OPTIONS = ("A", "B", "C", "D")


def get_student_name():
    """Prompt the user until a non-empty student name is entered."""
    while True:
        name = input("Enter your full name: ").strip()
        if name:
            return name
        print("Name cannot be empty. Please enter your name.\n")


def get_valid_answer():
    """Prompt the user until a valid choice (A, B, C, or D) is entered."""
    while True:
        answer = input("Your answer (A/B/C/D): ").strip().upper()
        if answer in VALID_OPTIONS:
            return answer
        print("Invalid input! Please enter only A, B, C, or D.")


def get_performance_level(percentage):
    """Return a beginner-friendly performance description based on percentage."""
    if percentage >= 85:
        return "Strong Baseline"
    if percentage >= 65:
        return "Good Foundation"
    if percentage >= 45:
        return "Developing Foundation"
    return "Beginner - Ready to Build Core Skills"


def run_assessment():
    """Run the 15-question CLI assessment, display feedback, and save JSON results."""
    total_questions = len(QUESTIONS)

    print("=" * 68)
    print("   CHALLENGE #62: ML SUMMER SCHOOL 2026 (AMAZON)")
    print("   Domain 1 - AI & Data Intelligence | Week 1 Baseline Assessment")
    print("=" * 68)
    print(f"Total Questions : {total_questions} (5 sections x 3 questions each)")
    print("Answer Format   : Enter A, B, C, or D for each question.")
    print("Results File    : results/baseline_result.json (saved upon completion)")
    print("-" * 68)

    student_name = get_student_name()
    assessment_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"\nWelcome, {student_name}! Let's begin the assessment.\n")

    section_stats = {}
    question_results = []
    correct_count = 0

    for item in QUESTIONS:
        section = item["section"]
        if section not in section_stats:
            section_stats[section] = {"correct": 0, "incorrect": 0, "total": 0}

        print("-" * 68)
        print(
            f"Question {item['number']} of {total_questions} | "
            f"Section: {section} | Difficulty: {item['difficulty']}"
        )
        print("-" * 68)
        print(item["question"])
        print()
        for letter in VALID_OPTIONS:
            print(f"  {letter}) {item['options'][letter]}")
        print()

        student_answer = get_valid_answer()
        correct_answer = item["correct_answer"]
        is_correct = student_answer == correct_answer

        section_stats[section]["total"] += 1
        if is_correct:
            correct_count += 1
            section_stats[section]["correct"] += 1
        else:
            section_stats[section]["incorrect"] += 1

        question_results.append(
            {
                "question_number": item["number"],
                "section": section,
                "difficulty": item["difficulty"],
                "question": item["question"],
                "options": item["options"],
                "student_answer": student_answer,
                "student_answer_text": item["options"][student_answer],
                "correct_answer": correct_answer,
                "correct_answer_text": item["options"][correct_answer],
                "is_correct": is_correct,
                "explanation": item["explanation"],
            }
        )
        print()

    incorrect_count = total_questions - correct_count
    percentage = round((correct_count / total_questions) * 100, 2)
    performance_level = get_performance_level(percentage)

    # Calculate section-wise percentages.
    section_wise_performance = {}
    for section, stats in section_stats.items():
        section_pct = round((stats["correct"] / stats["total"]) * 100, 2)
        section_wise_performance[section] = {
            "correct": stats["correct"],
            "incorrect": stats["incorrect"],
            "total": stats["total"],
            "percentage": section_pct,
        }

    # Display summary report.
    print("=" * 68)
    print("                    ASSESSMENT SUMMARY REPORT")
    print("=" * 68)
    print(f"Student Name      : {student_name}")
    print(f"Assessment Date   : {assessment_date}")
    print(f"Total Questions   : {total_questions}")
    print(f"Correct Answers   : {correct_count}")
    print(f"Incorrect Answers : {incorrect_count}")
    print(f"Score             : {correct_count}/{total_questions}")
    print(f"Percentage        : {percentage:.2f}%")
    print(f"Performance Level : {performance_level}")
    print("-" * 68)
    print("Section-Wise Performance:")
    for section, stats in section_wise_performance.items():
        print(
            f"  - {section:<35} : "
            f"{stats['correct']}/{stats['total']} ({stats['percentage']:.2f}%)"
        )

    # Display correct answers and beginner-friendly explanations for mistakes.
    print("=" * 68)
    print("                  ANSWER KEY & EXPLANATIONS")
    print("=" * 68)
    for result in question_results:
        status = "CORRECT" if result["is_correct"] else "INCORRECT"
        print(f"Q{result['question_number']} [{status}] - {result['section']}")
        print(
            f"   Your Answer    : {result['student_answer']}) {result['student_answer_text']}"
        )
        print(
            f"   Correct Answer : {result['correct_answer']}) {result['correct_answer_text']}"
        )
        if not result["is_correct"]:
            print(f"   Explanation    : {result['explanation']}")
        print()

    # Build JSON payload and save only after full completion.
    payload = {
        "challenge": "Challenge #62: ML Summer School 2026 (Amazon)",
        "domain": "Domain 1 - AI & Data Intelligence",
        "week": "Week 1",
        "student_name": student_name,
        "assessment_date": assessment_date,
        "total_questions": total_questions,
        "correct_answers": correct_count,
        "incorrect_answers": incorrect_count,
        "score": correct_count,
        "score_display": f"{correct_count}/{total_questions}",
        "percentage": percentage,
        "performance_level": performance_level,
        "section_wise_performance": section_wise_performance,
        "question_wise_results": question_results,
    }

    RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)
    with RESULTS_PATH.open("w", encoding="utf-8") as file:
        json.dump(payload, file, indent=2, ensure_ascii=False)

    print("=" * 68)
    print(f"Results saved successfully to: {RESULTS_PATH}")
    print("Next step: Update baseline_results.md and reports/week1_report.md")
    print("           with your actual scores above.")
    print("=" * 68)


if __name__ == "__main__":
    try:
        run_assessment()
    except (KeyboardInterrupt, EOFError):
        print("\n\nAssessment cancelled before completion. No results were saved.")
