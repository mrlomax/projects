# Luhn Algorithm Validator

This is a Python script I wrote to validate credit card numbers and other identification numbers using the Luhn algorithm (also known as the Luhn formula or modulus 10 algorithm). It's a simple checksum formula used to provide a basic check against accidental errors.

## What I Learned

This project was a great way to practice common data manipulation techniques in Python. I focused on:

- **String Manipulation:** Using slicing (`[::-1]`, `[::2]`) to reverse and select specific digits from the card number string.
- **Numerical Computations:** Performing arithmetic operations like doubling digits, summing their individual digits if the result is greater than 9, and using the modulo operator (`%`) to check for divisibility.
- **Type Conversion:** Converting characters to integers (`int()`) to perform calculations.

## Features

- Validates numerical identification numbers using the Luhn algorithm.
- Handles formatted input strings by automatically stripping dashes and spaces before validation.
- Written in clean, documented Python with type hints.

## Requirements

This script uses only Python's standard library, so no external packages are needed. All you need is **Python 3.x** installed.

## Usage

To run the script with the built-in example, save the code as `luhn.py` and execute it from your terminal:

```sh
python luhn.py
```

This will run the `main()` function, which validates a sample card number and prints the result:

```
VALID!
```

## Code Overview

- **`verify_card_number`**: The core function that takes a string of digits and implements the Luhn algorithm checksum.
- **`main`**: Provides an example usage, formats a sample card number string, and prints the final validation result to the console.

## Technologies Used

- **Language:** Python 3
- **Key Concepts:** Algorithmic Logic, String Manipulation, Slicing, Modulo Arithmetic
