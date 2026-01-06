"""
Fundamentals Practice
Author: Pushkar Arun Kadam

This script is for strengthening core programming logic.
"""

def is_even(number):
    return number % 2 == 0


def factorial(n):
    if n < 0:
        return None
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def main():
    print("Number Analysis")
    num = int(input("Enter a number: "))
    if is_even(num):
        print(f"{num} is even")
    else:
        print(f"{num} is odd")

    print(f"Factorial of {num} is {factorial(num)}")


if __name__ == "__main__":
    main()

