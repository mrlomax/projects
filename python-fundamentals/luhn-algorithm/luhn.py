def verify_card_number (card_number: str) -> bool:
    """Checks if a card number is valid using the Luhn algorithm.
    
    This algorithm works by:
    1. Reversing the card number
    2. Summing the digits in odd positions
    3. For digits in even positions, double them. If the result is two digits, sum those two digits
    4. Summing the results from steps 2 and 3
    5. If the total is divisble by 10, the number is valid
    
    Args:
        card_number: A string containing only the digits of the card number
        
    Returns:
        A boolean value: True if the card number is valid, False otherwise
    """
    sum_of_odd_digits = 0
    sum_of_even_digits = 0

    card_number_reversed = card_number[::-1]
    odd_digits = card_number_reversed[::2]
    even_digits = card_number_reversed[1::2]

    for digit in odd_digits:
        sum_of_odd_digits += int(digit)
    
    
    for digit in even_digits:
        number = int(digit) * 2
        if number >= 10:
            number = number // 10 + number % 10 #Add 1st & 2nd digits of number
        sum_of_even_digits += number
    
    total = sum_of_odd_digits + sum_of_even_digits
    return 0 == total % 10

def main ():
    """Defines a sample card number, removes formatting, validates it using the verify_card_number function and prints the result to console.    
    """
    card_number = '4111-1111-4555-1142'
    card_translation = str.maketrans({'-': '', ' ': ''})
    translated_card_number = card_number.translate(card_translation)
    if verify_card_number(translated_card_number):
        print('VALID!')
    else:
        print('INVALID!')

if __name__ == '__main__':
    main()