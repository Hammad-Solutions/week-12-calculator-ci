"""Basic arithmetic operations for the CI lab."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    # Return an exact integer zero when either operand is zero.
    if a == 0 or b == 0:
        return 0
    return a * b
