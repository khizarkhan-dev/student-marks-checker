# Student Marks Checker

A simple command-line application built with Python to calculate student marks and determine academic results across multiple subjects.

## Overview

The Student Marks Checker allows users to enter a student's name and marks in three subjects: English, Urdu, and Mathematics. It calculates the total marks, evaluates individual subject results, and determines the student's overall pass or fail status.

The project was developed as a practical exercise to strengthen Python fundamentals and apply programming concepts to a real-world scenario.

## Features

- **Student Input:** Accepts the student's name.
- **Marks Entry:** Takes marks for three different subjects.
- **Total Calculation:** Calculates the combined marks using Python's built-in `sum()` function.
- **Subject-wise Evaluation:** Checks whether the student passes or fails each subject.
- **Overall Result:** Determines the final result based on the subject-wise passing criteria.
- **Clear Output:** Displays individual subject results and the overall outcome.

## Technologies Used

- Python 3
- Built-in Python functions and data structures

## Concepts Practised

This project demonstrates the practical use of:

- Variables and data types
- User input with `input()`
- Type conversion using `int()`
- Tuples
- Loops (`for`)
- Conditional statements (`if/else`)
- `enumerate()`
- Built-in `sum()` function
- Logical operators (`or`)
- F-strings

## How to Run

1. Make sure Python 3 is installed on your system.
2. Clone this repository or download the source file.
3. Open a terminal in the project directory.
4. Run the following command:

```bash
python student_marks_checker.py
```

5. Enter the student's name and marks when prompted.

## Passing Criteria

A student must score **at least 40 marks in each subject** to pass overall.

If the student scores below 40 in any subject, the overall result is Fail.

## Project Structure

```text
student-marks-checker/
│
├── student_marks_checker.py
└── README.md
```

## Future Improvements

Potential enhancements for future versions:

- Input validation for incorrect or out-of-range marks.
- Support for multiple student records.
- Percentage and grade calculation.
- A menu-driven interface.
- Saving student records to a file.

## Author

**Khizar Khan**

Aspiring Python Developer | Computer Science Student

---

*This project is part of my ongoing Python learning journey, focused on building practical projects and strengthening programming fundamentals.*
