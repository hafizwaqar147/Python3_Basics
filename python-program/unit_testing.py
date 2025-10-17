import unittest

# Calculator functions
def add(x, y):
    """Return the sum of x and y."""
    return x + y

def subtract(x, y):
    """Return the difference of x and y."""
    return x - y

def multiply(x, y):
    """Return the product of x and y."""
    return x * y

def divide(x, y):
    """
    Return the quotient of x and y.
    Raise ValueError if y is zero to avoid division by zero.
    """
    if y == 0:
        raise ValueError("Cannot divide by zero!")
    return x / y

# Unit test class
class TestCalculator(unittest.TestCase):
    """TestCase class to test calculator functions."""

    def test_add(self):
        self.assertEqual(add(10, 5), 15)
        self.assertEqual(add(-1, 1), 0)
        self.assertEqual(add(0, 0), 0)

    def test_subtract(self):
        self.assertEqual(subtract(10, 5), 5)
        self.assertEqual(subtract(-1, 1), -2)
        self.assertEqual(subtract(0, 0), 0)

    def test_multiply(self):
        self.assertEqual(multiply(10, 5), 50)
        self.assertEqual(multiply(-1, 1), -1)
        self.assertEqual(multiply(0, 5), 0)

    def test_divide(self):
        self.assertEqual(divide(10, 2), 5)
        self.assertEqual(divide(-10, 2), -5)
        self.assertAlmostEqual(divide(5, 2), 2.5)  # float division test

        # Check for ValueError on division by zero
        with self.assertRaises(ValueError):
            divide(10, 0)

if __name__ == "__main__":
    print("Running unit tests...")
    unittest.main()