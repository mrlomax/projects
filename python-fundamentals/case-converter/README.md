# CamelCase to Snake Case Converter

This is a Python script I wrote to convert strings from `PascalCase` or `camelCase` into `snake_case`. This project served as a practical exercise to understand and implement Python's powerful list comprehensions by refactoring a traditional `for` loop.



## What I Learned

This project was a practical exercise in understanding different ways to construct lists in Python. My learning focused on:

- **The `for` loop Method:** First, implementing the program with a traditional `for` loop. This approach establishes the core logic by iterating through the string and using `.append()` to build a new list step-by-step.

  **_Before (Using a `for` loop):_**
  ```python
  def convert_to_snake_case_loop(text: str) -> str:
      snake_cased_char_list = []
      for char in text:
          if char.isupper():
              converted_character = '_' + char.lower()
              snake_cased_char_list.append(converted_character)
          else:
              snake_cased_char_list.append(char)
      snake_cased_string = ''.join(snake_cased_char_list)
      clean_snake_cased_string = snake_cased_string.strip('_')
      return clean_snake_cased_string
  ```

- **List Comprehension:** Then, refactoring the loop into a single, more concise **list comprehension**. This achieves the same result by combining the iteration and conditional logic into one expressive line of code.

  **_After (Using a List Comprehension):_**
  ```python
  def convert_to_snake_case(pascal_or_camel_cased_string: str) -> str:
      """Converts pascal or camel cased strings to snake case"""
      snake_cased_char_list = [
          '_' + char.lower() if char.isupper() else char
          for char in pascal_or_camel_cased_string
      ]
      return ''.join(snake_cased_char_list).strip('_')
  ```

## Features

- Converts strings from `PascalCase` to `snake_case` (e.g., `MyVariableName` -> `my_variable_name`).
- Converts strings from `camelCase` to `snake_case` (e.g., `myVariableName` -> `my_variable_name`).
- Demonstrates a refactoring from a multi-line `for` loop to a single, concise list comprehension.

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

## Code Overview

- **`convert_to_snake_case`**: The main function that contains the list comprehension logic to convert a `PascalCase` or `camelCase` string into `snake_case`.
- **`main`**: A simple execution block that demonstrates the function's usage with an example string and prints the result.

## Technologies Used

- **Language:** Python 3
- **Key Concepts:** List Comprehension, String Manipulation, Conditional Expressions, `for` loops
