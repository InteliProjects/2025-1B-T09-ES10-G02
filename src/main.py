def add(a, b):
    """Add two numbers together and return the result."""
    return a + b

def multiply(a, b):
    """Multiply two numbers together and return the result."""
    return a * b

def divide(a, b):
    """Divide first number by second number and return the result."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def subtract(a, b):
    """Subtract second number from first number and return the result."""
    return a - b

if __name__ == "__main__":
    print("Simple math operations:")
    print(f"2 + 3 = {add(2, 3)}")
    print(f"4 * 5 = {multiply(4, 5)}")
    print(f"10 / 2 = {divide(10, 2)}")
    print(f"7 - 3 = {subtract(7, 3)}") 