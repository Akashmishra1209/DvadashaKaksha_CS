"""
Write a code where you use the wrong number of arguments for a method (say sqrt() or pow()). Use the exception handling process to catch the ValueError exception

IMPORTANT:- In Python, When giving wrong number of arguement occurs TypeError Not ValueError
"""
import math

try:
    print(math.sqrt(81,4))
except ValueError and TypeError:
    print("Function only accepts one arguement")