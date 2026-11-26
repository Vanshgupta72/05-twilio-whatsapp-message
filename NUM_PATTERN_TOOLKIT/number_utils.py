"""Validated integer utilities used by the Number & Pattern Toolkit."""
import math

def _require_int(value, name="number"):
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an integer.")
    return value

def check_even_odd(number):
    number = _require_int(number)
    return "Even" if number % 2 == 0 else "Odd"

def numbers_upto(limit):
    limit = _require_int(limit, "limit")
    if limit < 0:
        raise ValueError("Limit cannot be negative.")
    return list(range(1, limit + 1))

def calculate_sum(number):
    number = _require_int(number)
    if number < 0:
        raise ValueError("Number cannot be negative.")
    return number * (number + 1) // 2

def calculate_factorial(number):
    number = _require_int(number)
    if number < 0:
        raise ValueError("Factorial is undefined for negative integers.")
    return math.factorial(number)

def is_prime(number):
    number = _require_int(number)
    if number <= 1: return False
    if number <= 3: return True
    if number % 2 == 0 or number % 3 == 0: return False
    divisor = 5
    while divisor * divisor <= number:
        if number % divisor == 0 or number % (divisor + 2) == 0: return False
        divisor += 6
    return True

def multiplication_table(number, limit=10):
    number = _require_int(number)
    limit = _require_int(limit, "limit")
    if limit < 1: raise ValueError("Limit must be at least 1.")
    return [f"{number} x {i} = {number * i}" for i in range(1, limit + 1)]

def reverse_number(number):
    number = _require_int(number)
    sign = -1 if number < 0 else 1
    return sign * int(str(abs(number))[::-1])

def digit_count(number):
    number = _require_int(number)
    return len(str(abs(number)))

def is_armstrong(number):
    number = _require_int(number)
    if number < 0: return False
    digits = [int(digit) for digit in str(number)]
    power = len(digits)
    return sum(digit ** power for digit in digits) == number

def is_palindrome(number):
    number = _require_int(number)
    return number >= 0 and str(number) == str(number)[::-1]

def fibonacci(count):
    count = _require_int(count, "count")
    if count < 0: raise ValueError("Count cannot be negative.")
    sequence, a, b = [], 0, 1
    for _ in range(count):
        sequence.append(a)
        a, b = b, a + b
    return sequence

def calculate_gcd(a, b):
    return math.gcd(_require_int(a, "a"), _require_int(b, "b"))

def calculate_lcm(a, b):
    a, b = _require_int(a, "a"), _require_int(b, "b")
    if a == 0 or b == 0: return 0
    return abs(a * b) // math.gcd(a, b)

def is_perfect(number):
    number = _require_int(number)
    if number <= 1: return False
    total = 1
    for divisor in range(2, math.isqrt(number) + 1):
        if number % divisor == 0:
            total += divisor
            paired = number // divisor
            if paired != divisor: total += paired
    return total == number
