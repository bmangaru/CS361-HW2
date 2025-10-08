def factorial(n: int) -> int:
    """
    Calculate the factorial of a non-negative integer n.
    Raises:
        TypeError: if n is not an int
        ValueError: if n is negative
    Returns:
        int: n!
    """
    if not isinstance(n, int):
        raise TypeError("Input must be an integer")
    if n < 0:
        raise ValueError("Input must be non-negative")

    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def fibonacci(n: int) -> int:
    """
    Calculate the nth Fibonacci number, where fibonacci(0) = 0, fibonacci(1) = 1.
    Raises:
        TypeError: if n is not an int
        ValueError: if n is negative
    Returns:
        int: the nth Fibonacci number
    """
    if not isinstance(n, int):
        raise TypeError("Input must be an integer")
    if n < 0:
        raise ValueError("Input must be non-negative")

    if n == 0:
        return 0
    elif n == 1:
        return 1

    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


# Basic tests
if __name__ == "__main__":
    test_values = [0, 1, 5, 10]

    print("Factorial tests:")
    for val in test_values:
        print(f"{val}! = {factorial(val)}")

    print("\nFibonacci tests:")
    for val in test_values:
        print(f"fibonacci({val}) = {fibonacci(val)}")

    # Testing error handling
    try:
        factorial(-1)
    except Exception as e:
        print("\nFactorial error test:", e)

    try:
        fibonacci(-1)
    except Exception as e:
        print("Fibonacci error test:", e)
