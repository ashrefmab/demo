#!/usr/bin/env python3
"""
Dummy Python Script
A simple script demonstrating basic Python functionality.
"""

def greet(name):
    """Greet a person by name."""
    return f"Hello, {name}!"

def calculate_sum(numbers):
    """Calculate the sum of a list of numbers."""
    return sum(numbers)

def main():
    """Main function to run the dummy script."""
    print("=== Dummy Python Script ===")
    print()

    # Greeting example
    name = "World"
    print(greet(name))
    print()

    # Calculation example
    numbers = [1, 2, 3, 4, 5]
    result = calculate_sum(numbers)
    print(f"Sum of {numbers} = {result}")
    print()

    # Simple loop example
    print("Counting to 5:")
    for i in range(1, 6):
        print(f"  {i}")
    print()

    print("Script completed successfully!")

if __name__ == "__main__":
    main()
