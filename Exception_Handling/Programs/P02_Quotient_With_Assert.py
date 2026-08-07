"""
Use assert statement in Question No. 3 to test the
division expression in the program.
"""

a = int(input("Enter the value of a: "))
b = int(input("Enter the value of b: "))

try:
    assert b != 0, "Sorry, denominator cannot be zero"
    print(a / b)
except AssertionError as e:
    print(e)