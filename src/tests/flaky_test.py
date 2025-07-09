import unittest
import sys
import os
import time
import random
import pytest

# Add the parent directory to the path so we can import main
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

class TestFlakyBehavior(unittest.TestCase):
    @pytest.mark.flaky
    def test_simulated_flaky_but_always_passes(self):
        """
        This test simulates flaky behavior by adding random delays,
        but it will always pass. It's useful for demonstrating CI pipeline
        behavior with potentially unstable tests.
        """
        # Simulate some random processing time
        delay = random.uniform(0.1, 1.0)
        time.sleep(delay)
        
        # Log something to show the test ran with different timing
        print(f"Flaky test executed with delay of {delay:.2f} seconds")
        
        # This will always pass
        self.assertTrue(True)
    
    @pytest.mark.slow
    def test_resource_intensive_but_passes(self):
        """
        This test simulates a resource-intensive operation
        but always passes in the end.
        """
        # Create a list with random numbers
        data = [random.random() for _ in range(10000)]
        
        # Do some "intensive" operations
        sorted_data = sorted(data)
        sum_data = sum(data)
        
        # This will always pass
        self.assertLessEqual(sum_data, 10000)
        self.assertEqual(len(sorted_data), 10000)

# Add pytest-style flaky tests
@pytest.mark.flaky
def test_flaky_timing():
    """Test that simulates flaky timing behavior but always passes."""
    # Random delay between 0.2 and 2 seconds
    delay = random.uniform(0.2, 2.0)
    time.sleep(delay)
    
    # Perform a calculation that always results in the same value
    result = sum(range(100))
    assert result == 4950  # Sum of numbers 0-99

@pytest.mark.slow
def test_slow_calculation():
    """Test that performs a slow calculation but always passes."""
    # Generate a large dataset
    large_dataset = [random.randint(1, 1000) for _ in range(50000)]
    
    # Perform operations that take time
    sorted_data = sorted(large_dataset)
    filtered_data = [x for x in sorted_data if x % 2 == 0]
    
    # Assertions that will always pass
    assert len(sorted_data) == len(large_dataset)
    assert all(filtered_data[i] <= filtered_data[i+1] for i in range(len(filtered_data)-1))
    assert all(x % 2 == 0 for x in filtered_data)

if __name__ == '__main__':
    unittest.main() 