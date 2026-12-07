"""Reusable mathematical functions for main.py."""

def factorial(n):
    """Return the factorial of a non-negative integer."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    result = 1
    for number in range(2, n + 1):
        result *= number
    return result

def is_prime(n):
    """Return True if n is a prime number; otherwise return False."""
    if n < 2:
        return False
    for divisor in range(2, int(n ** 0.5) + 1):
        if n % divisor == 0:
            return False
    return True

def reverse_number(n):
    """Return the integer formed by reversing the digits of n."""
    sign = -1 if n < 0 else 1
    reversed_digits = int(str(abs(n))[::-1])
    return sign * reversed_digits

""" Q3. Program as a Module """
