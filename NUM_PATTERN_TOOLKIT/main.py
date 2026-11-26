try:
    from .number_utils import (
        check_even_odd, calculate_sum, calculate_factorial, is_prime,
        multiplication_table, reverse_number, digit_count, is_armstrong,
        is_palindrome, fibonacci, calculate_gcd, calculate_lcm, is_perfect,
    )
    from .patterns import (
        star_triangle, inverted_star_triangle, square, number_triangle,
        same_number_triangle, reverse_number_triangle, binary_triangle,
        number_pyramid, star_pyramid, inverted_star_pyramid, diamond,
    )
except ImportError:
    from number_utils import (
        check_even_odd, calculate_sum, calculate_factorial, is_prime,
        multiplication_table, reverse_number, digit_count, is_armstrong,
        is_palindrome, fibonacci, calculate_gcd, calculate_lcm, is_perfect,
    )
    from patterns import (
        star_triangle, inverted_star_triangle, square, number_triangle,
        same_number_triangle, reverse_number_triangle, binary_triangle,
        number_pyramid, star_pyramid, inverted_star_pyramid, diamond,
    )


def show_lines(lines):
    for line in lines:
        print(line)


def main():
    while True:
        print("\n===== NUMBER & PATTERN TOOLKIT =====")
        print("1. Even/Odd  2. Sum  3. Factorial  4. Prime")
        print("5. Multiplication Table  6. Reverse  7. Digit Count")
        print("8. Armstrong  9. Palindrome  10. Fibonacci")
        print("11. GCD  12. LCM  13. Perfect Number")
        print("14. Star Triangle  15. Inverted Triangle  16. Square")
        print("17. Number Triangle  18. Same Number Triangle")
        print("19. Reverse Number Triangle  20. Binary Triangle")
        print("21. Number Pyramid  22. Star Pyramid")
        print("23. Inverted Star Pyramid  24. Diamond  0. Exit")

        choice = input("Choose an operation: ").strip()
        if choice == "0":
            print("Goodbye!")
            break

        try:
            if choice in {"11", "12"}:
                a = int(input("Enter first integer: "))
                b = int(input("Enter second integer: "))
                result = calculate_gcd(a, b) if choice == "11" else calculate_lcm(a, b)
                print("Result:", result)
                continue

            number = int(input("Enter an integer: "))

            operations = {
                "1": lambda: check_even_odd(number),
                "2": lambda: calculate_sum(number),
                "3": lambda: calculate_factorial(number),
                "4": lambda: is_prime(number),
                "5": lambda: multiplication_table(number),
                "6": lambda: reverse_number(number),
                "7": lambda: digit_count(number),
                "8": lambda: is_armstrong(number),
                "9": lambda: is_palindrome(number),
                "10": lambda: fibonacci(number),
                "13": lambda: is_perfect(number),
            }
            if choice in operations:
                result = operations[choice]()
                show_lines(result) if isinstance(result, list) else print("Result:", result)
                continue

            pattern_operations = {
                "14": star_triangle, "15": inverted_star_triangle, "16": square,
                "17": number_triangle, "18": same_number_triangle,
                "19": reverse_number_triangle, "20": binary_triangle,
                "21": number_pyramid, "22": star_pyramid,
                "23": inverted_star_pyramid, "24": diamond,
            }
            if choice in pattern_operations:
                if number < 1:
                    raise ValueError("Pattern size must be at least 1.")
                show_lines(pattern_operations[choice](number))
            else:
                print("Invalid option.")
        except ValueError as exc:
            print(f"Invalid input: {exc}")


if __name__ == "__main__":
    main()
