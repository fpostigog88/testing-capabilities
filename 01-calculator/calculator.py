#!/usr/bin/env python3
"""CLI Calculator - Basic arithmetic operations with history."""

import sys
from typing import List, Optional


def add(a: float, b: float) -> float:
    """Return the sum of two numbers."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return the difference of two numbers."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of two numbers."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return the quotient of two numbers. Raises ValueError on division by zero."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def power(a: float, b: float) -> float:
    """Return a raised to the power of b."""
    return a ** b


def main() -> None:
    """Run the calculator REPL."""
    print("CLI Calculator — type 'quit' to exit")
    print("Usage: <number> <operator> <number>")
    print("Operators: +, -, *, /, **")
    
    while True:
        expr = input("
> ").strip()
        if expr.lower() in ("quit", "exit", "q"):
            break
        
        parts = expr.split()
        if len(parts) != 3:
            print("Error: Expected format: <num> <op> <num>")
            continue
        
        try:
            a, op, b = float(parts[0]), parts[1], float(parts[2])
        except ValueError:
            print("Error: Both operands must be numbers")
            continue
        
        ops = {"+": add, "-": subtract, "*": multiply, "/": divide, "**": power}
        if op not in ops:
            print(f"Error: Unknown operator '{op}'")
            continue
        
        try:
            result = ops[op](a, b)
            print(f"Result: {result}")
        except ValueError as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
