# 01 - CLI Calculator

A simple command-line calculator supporting basic arithmetic operations.

## Features

- Addition, subtraction, multiplication, division, exponentiation
- REPL interface with input validation
- Error handling for division by zero

## Usage

```bash
cd 01-calculator
python calculator.py
```

Then type expressions like:
```
> 10 + 5
Result: 15.0
> 20 / 4
Result: 5.0
> 2 ** 8
Result: 256.0
> quit
```

## Project Structure

```
01-calculator/
├── calculator.py    # Main application
└── README.md        # Documentation
```

## Requirements

- Python 3.8+
- No external dependencies

## Functions

| Function | Description |
|----------|-------------|
| `add(a, b)` | Returns a + b |
| `subtract(a, b)` | Returns a - b |
| `multiply(a, b)` | Returns a * b |
| `divide(a, b)` | Returns a / b (raises ValueError on zero) |
| `power(a, b)` | Returns a ** b |
