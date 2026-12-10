#!/usr/bin/env python3
# Created By: Fred
# Date: Feb 18 2008
# Calculates and displays the result of an operation.


def calculate(sign, first_number, second_number):
    if sign == "+":
        result = first_number + second_number
    elif sign == "-":
        result = first_number - second_number
    elif sign == "*":
        result = first_number * second_number
    elif sign == "/":
        result = first_number / second_number
    elif sign == "%":
        result = first_number % second_number
    else:
        result = -1
    return result


def main():
    print("This program performs calculations between two numbers.")
    user_sign = input("Enter an operation sign (+, -, /, %, *): ")
    first_number_str = input("Enter your first number: ")
    second_number_str = input("Enter your second number: ")
    try:
        first_number_float = float(first_number_str)
        second_number_float = float(second_number_str)
        operation = calculate(user_sign, first_number_float, second_number_float)
        if operation == -1:
            print("Please, enter a valid operator.")
        else:
            print(
                "The result of {} {} {} = {}".format(
                    first_number_float, user_sign, second_number_float, operation
                )
            )
    except ValueError:
        print("One of your number is not a valid one. Please, enter a new one.")


if __name__ == "__main__":

    main()
