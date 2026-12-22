"""Integer factorial for non-negative numbers."""


def factorial(n):
    """Return n!; reject negative and non-integer arguments."""
    if type(n) is not int:
        raise TypeError("expected an integer")
    if n < 0:
        raise ValueError("expected a non-negative number")
    result = 1
    for value in range(2, n + 1):
        result *= value
    return result
