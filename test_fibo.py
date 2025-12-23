"""
Bộ Unit Test cho hàm fibonacci(n).

Sử dụng thư viện unittest của Python.

Giải thích: Hàm fibonacci(n) trả về số Fibonacci tại vị trí n.
Nếu n là số âm, hàm trả về 0.
"""

import unittest

from fibo import fibonacci


class TestFibonacci(unittest.TestCase):
    """Lớp test cho hàm fibonacci."""

    # Test case thông thường

    def test_fibonacci_n_zero(self):
        """Test: n = 0, kỳ vọng trả về 0."""
        self.assertEqual(fibonacci(0), 0)

    def test_fibonacci_n_one(self):
        """Test: n = 1, kỳ vọng trả về 1."""
        self.assertEqual(fibonacci(1), 1)

    def test_fibonacci_n_two(self):
        """Test: n = 2, kỳ vọng trả về 1 (0+1)."""
        self.assertEqual(fibonacci(2), 1)

    def test_fibonacci_n_five(self):
        """Test: n = 5, kỳ vọng trả về 5 (dãy: 0,1,1,2,3,5)."""
        self.assertEqual(fibonacci(5), 5)

    def test_fibonacci_n_ten(self):
        """Test: n = 10, kỳ vọng trả về 55."""
        self.assertEqual(fibonacci(10), 55)

    # Test case biên - Số âm

    def test_fibonacci_negative_one(self):
        """Test: n = -1, kỳ vọng trả về 0 (số âm)."""
        self.assertEqual(fibonacci(-1), 0)

    def test_fibonacci_negative_five(self):
        """Test: n = -5, kỳ vọng trả về 0 (số âm)."""
        self.assertEqual(fibonacci(-5), 0)

    def test_fibonacci_negative_large(self):
        """Test: n = -100, kỳ vọng trả về 0 (số âm)."""
        self.assertEqual(fibonacci(-100), 0)

    # Test case số lớn

    def test_fibonacci_n_twenty(self):
        """Test: n = 20, kỳ vọng trả về 6765."""
        self.assertEqual(fibonacci(20), 6765)

    def test_fibonacci_n_thirty(self):
        """Test: n = 30, kỳ vọng trả về 832040."""
        self.assertEqual(fibonacci(30), 832040)

    def test_fibonacci_n_fifty(self):
        """Test: n = 50, kỳ vọng trả về 12586269025."""
        self.assertEqual(fibonacci(50), 12586269025)

    # Test case bổ sung

    def test_fibonacci_n_three(self):
        """Test: n = 3, kỳ vọng trả về 2 (dãy: 0,1,1,2)."""
        self.assertEqual(fibonacci(3), 2)

    def test_fibonacci_n_four(self):
        """Test: n = 4, kỳ vọng trả về 3 (dãy: 0,1,1,2,3)."""
        self.assertEqual(fibonacci(4), 3)

    def test_fibonacci_sequence_consistency(self):
        """Test: Kiểm tra tính nhất quán của dãy Fibonacci."""
        expected_sequence = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
        for i, expected in enumerate(expected_sequence):
            with self.subTest(i=i):
                self.assertEqual(fibonacci(i), expected)


if __name__ == '__main__':
    unittest.main(verbosity=2)
