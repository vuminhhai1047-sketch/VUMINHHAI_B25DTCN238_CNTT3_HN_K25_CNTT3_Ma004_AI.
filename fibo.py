"""Module chứa hàm tính số Fibonacci."""


def fibonacci(n):
    """
    Tính số Fibonacci thứ n.

    Args:
        n (int): Vị trí trong dãy Fibonacci (0-indexed).

    Returns:
        int: Số Fibonacci tại vị trí n, trả về 0 nếu n là số âm.

    Examples:
        >>> fibonacci(0)
        0
        >>> fibonacci(1)
        1
        >>> fibonacci(5)
        5
        >>> fibonacci(10)
        55
    """
    if n <= 0:
        return 0
    if n == 1:
        return 1

    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b

    return b
