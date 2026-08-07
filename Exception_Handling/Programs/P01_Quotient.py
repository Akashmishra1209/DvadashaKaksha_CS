"""
Write a code to accept two numbers and display the quotient. Appropriate
exception should be raised if the user enters the second
number (denominator) as zero (0).
"""

a = int(input("Enter the value of a: "))
b = int(input("Enter the value of b: "))

try:
    if b ==0:
        raise ZeroDivisionError
    print(a/b)
except ZeroDivisionError:
    print("Division by zero is not possible")