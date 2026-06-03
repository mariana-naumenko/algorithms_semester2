def recursive_factorial(n):

    # Base case
    if n < 0:
        return False

    if n == 0 or n == 1:
        return 1

    # Recursive call
    return n * recursive_factorial(n - 1)

print(recursive_factorial(5))
