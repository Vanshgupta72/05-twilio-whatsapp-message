"""Functions that return printable number and star patterns."""
def _validate_rows(rows):
    if isinstance(rows, bool) or not isinstance(rows, int):
        raise TypeError("Pattern size must be an integer.")
    if rows < 0:
        raise ValueError("Pattern size cannot be negative.")
    return rows

def star_triangle(rows):
    rows = _validate_rows(rows)
    return ["*" * i for i in range(1, rows + 1)]

def inverted_star_triangle(rows):
    rows = _validate_rows(rows)
    return ["*" * i for i in range(rows, 0, -1)]

def square(size):
    size = _validate_rows(size)
    return ["*" * size for _ in range(size)]

def number_triangle(rows):
    rows = _validate_rows(rows)
    return ["".join(str(number) for number in range(1, row + 1)) for row in range(1, rows + 1)]

def same_number_triangle(rows):
    rows = _validate_rows(rows)
    return ["".join(str(row) for _ in range(row)) for row in range(1, rows + 1)]

def reverse_number_triangle(rows):
    rows = _validate_rows(rows)
    return ["".join(str(number) for number in range(1, rows - row + 2)) for row in range(1, rows + 1)]

def binary_triangle(rows):
    rows = _validate_rows(rows)
    result = []
    for row in range(1, rows + 1):
        value = row % 2
        result.append("".join(str(value ^ (index % 2)) for index in range(row)))
    return result

def number_pyramid(rows):
    rows = _validate_rows(rows)
    return [(" " * (rows - row)) + "".join(str(number) for number in range(1, row + 1)) for row in range(1, rows + 1)]

def star_pyramid(rows):
    rows = _validate_rows(rows)
    return [(" " * (rows - row)) + ("*" * (2 * row - 1)) for row in range(1, rows + 1)]

def inverted_star_pyramid(rows):
    rows = _validate_rows(rows)
    return [(" " * row) + ("*" * (2 * (rows - row) + 1)) for row in range(rows)]

def diamond(rows):
    rows = _validate_rows(rows)
    top = star_pyramid(rows)
    bottom = [(" " * row) + ("*" * (2 * (rows - row) - 1)) for row in range(rows - 1, 0, -1)]
    return top + bottom
