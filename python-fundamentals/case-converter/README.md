# CamelCase to Snake Case Converter

This is a Python script I wrote to convert strings from `PascalCase` or `camelCase` into `snake_case`. This project served as a practical exercise to understand and implement Python's list comprehensions.



## Learning Journey

The main goal of this project was to understand and contrast two different ways of building lists in Python. I approached the problem in two phases:

1.  **The `for` loop Method:** I first built the converter using a traditional `for` loop. This involved iterating through the input string and using conditional logic to build a new list of characters with the `.append()` method. This approach established the core logic.

2.  **Refactoring with List Comprehension:** I then refactored the solution to use a **list comprehension**. This allowed me to achieve the exact same result in a single, more concise, and "Pythonic" line of code, creating the new list without an explicit loop or `.append()`.

## Features

- Converts strings from `PascalCase` to `snake_case` (e.g., `MyVariableName` -> `my_variable_name`).
- Converts strings from `camelCase` to `snake_case` (e.g., `myVariableName` -> `my_variable_name`).
- Demonstrates both a traditional `for` loop implementation and a more concise list comprehension solution.

## Requirements

This script uses only Python's standard library, so no external packages are needed. All you need is **Python 3.x** installed.

## Usage

To run the script with the built-in example, save the code as `snake_case_converter.py` and execute it from your terminal:

```sh
python snake_case_converter.py
```

This will run the `main()` function and produce the following output:

```
a_long_and_complex_string
```

## Technologies Used

- **Language:** Python 3
- **Key Concepts:** List Comprehension, String Manipulation, Conditional Expressions, `for` loops
