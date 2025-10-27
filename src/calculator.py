"""
Simple Calculator Application
This application demonstrates a basic calculator for GitLab CI/CD pipeline
"""

class Calculator:
    """Basic Calculator class with common operations"""
    
    def add(self, a, b):
        """Add two numbers"""
        return a + b
    
    def subtract(self, a, b):
        """Subtract b from a"""
        return a - b
    
    def multiply(self, a, b):
        """Multiply two numbers"""
        # Enhanced multiply function with type checking
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            raise TypeError("Both arguments must be numbers")
        return a * b
    
    def divide(self, a, b):
        """Divide a by b"""
        if b == 0:
            raise ValueError("Cannot divide by zero!")
        return a / b
    
    def power(self, a, b):
        """Calculate a raised to power b"""
        return a ** b


def main():
    """Main function to demonstrate calculator usage"""
    calc = Calculator()
    
    print("=== Simple Calculator ===")
    print(f"5 + 3 = {calc.add(5, 3)}")
    print(f"10 - 4 = {calc.subtract(10, 4)}")
    print(f"6 * 7 = {calc.multiply(6, 7)}")
    print(f"20 / 4 = {calc.divide(20, 4)}")
    print(f"2 ^ 8 = {calc.power(2, 8)}")
    print("\nCalculator application running successfully!")


if __name__ == "__main__":
    main()
