# 03 - Password Generator

A secure random password generator with entropy calculation.

## Features

- Cryptographically secure random generation (uses `secrets` module)
- Configurable character sets (upper, lower, digits, symbols)
- Entropy estimation for password strength
- Batch generation (multiple passwords at once)
- Guaranteed inclusion of at least one character from each selected set

## Usage

```bash
cd 03-password-generator

# Generate a default 16-character password
python password_generator.py

# Generate 5 passwords of length 20
python password_generator.py -l 20 -n 5

# Generate password without symbols
python password_generator.py --no-symbols

# Generate password with only digits and lowercase
python password_generator.py --no-upper --no-symbols
```

## Project Structure

```
03-password-generator/
├── password_generator.py  # Main script
└── README.md              # Documentation
```

## Requirements

- Python 3.8+
- No external dependencies

## Functions

| Function | Description |
|----------|-------------|
| `generate_password(...)` | Creates a secure random password |
| `calculate_entropy(pwd)` | Returns password entropy in bits |

## CLI Options

| Flag | Description |
|------|-------------|
| `-l, --length` | Password length (default: 16) |
| `-n, --count` | Number of passwords (default: 1) |
| `--no-upper` | Exclude uppercase letters |
| `--no-lower` | Exclude lowercase letters |
| `--no-digits` | Exclude digits |
| `--no-symbols` | Exclude special symbols |
