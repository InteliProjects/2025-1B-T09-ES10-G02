import unittest
import sys
import os
import pytest

# Add the parent directory to the path so we can import main
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from main import add, multiply, divide, subtract

class TestMathFunctions(unittest.TestCase):
    @pytest.mark.fast
    def test_add(self):
        """Test that the add function works correctly."""
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)
        self.assertEqual(add(0, 0), 0)
    
    @pytest.mark.fast
    def test_multiply(self):
        """Test that the multiply function works correctly."""
        self.assertEqual(multiply(2, 3), 6)
        self.assertEqual(multiply(-1, 1), -1)
        self.assertEqual(multiply(0, 5), 0)
    
    @pytest.mark.fast
    def test_divide(self):
        """Test that the divide function works correctly."""
        self.assertEqual(divide(6, 3), 2)
        self.assertEqual(divide(5, 2), 2.5)
        with self.assertRaises(ValueError):
            divide(1, 0)
    
    @pytest.mark.fast
    def test_subtract(self):
        """Test that the subtract function works correctly."""
        self.assertEqual(subtract(5, 3), 2)
        self.assertEqual(subtract(2, 5), -3)
        self.assertEqual(subtract(0, 0), 0)
    
    @pytest.mark.fast
    def test_always_passes(self):
        """This test will always pass."""
        self.assertTrue(True)

# Add pytest-style tests that use fixtures
@pytest.mark.fast
def test_add_with_fixture(sample_data):
    """Test add function using pytest fixture."""
    numbers = sample_data["numbers"]
    assert add(numbers[0], numbers[1]) == 3
    assert add(sum(numbers[:3]), sum(numbers[3:])) == sample_data["expected_sum"]

@pytest.mark.fast
def test_multiply_with_fixture(sample_data):
    """Test multiply function using pytest fixture."""
    numbers = sample_data["numbers"]
    assert multiply(numbers[0], numbers[1]) == 2
    # Product of first two times product of last three should equal total product
    assert multiply(numbers[0] * numbers[1], numbers[2] * numbers[3] * numbers[4]) == sample_data["expected_product"]

if __name__ == '__main__':
    unittest.main() 