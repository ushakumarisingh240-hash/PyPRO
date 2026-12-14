# Day 3 - Number Toolkit (Level 1): square, cube, even/odd, factorial using functions

def square(n):
    return n * n

def cube(n):
    return n * n * n

def is_even(n):
    return n % 2 == 0

def factorial(n):
    if n < 0:
        return "not defined for negative numbers"
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

n = int(input("Enter a number: "))

print(f"Square: {square(num)}")
print(f"Cube: {cube(num)}")
print(f"Even: {is_even(num)}")
print(f"Factorial: {factorial(num)}")