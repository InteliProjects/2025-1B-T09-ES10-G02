A simple Python project with tests that always pass, including some simulated flaky tests. This project demonstrates CI/CD pipeline integration with Nix.

## Project Structure

```
.
├── flake.nix           # Nix flake for development and CI
├── src/
│   ├── main.py         # Main application with math functions
│   └── tests/          # Test directory
│       ├── __init__.py
│       ├── test_main.py    # Tests for main.py (always pass)
│       └── flaky_test.py   # Simulated flaky tests (always pass but with random behavior)
```

## Running with Nix

If you have Nix with flakes enabled:

```bash
# Enter development shell
nix develop

# Run tests
python -m pytest

# Run application
python src/main.py
```

## Running without Nix

```bash
# Install dependencies
pip install pytest pytest-cov

# Run tests
python -m pytest

# Run application
python src/main.py
```

## CI/CD Integration

This project is designed to demonstrate CI/CD pipeline integration with tests that always pass but simulate flaky behavior. The tests in `flaky_test.py` introduce random delays and resource usage to show how pipelines handle varying execution times.
