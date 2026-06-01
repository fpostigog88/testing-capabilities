#!/usr/bin/env python3
"""Password Generator — Secure random password generator."""

import secrets
import string
import argparse
from typing import List


def generate_password(length: int = 16, use_upper: bool = True, use_lower: bool = True,
                      use_digits: bool = True, use_symbols: bool = True) -> str:
    """Generate a cryptographically secure random password.
    
    Args:
        length: Password length (default 16)
        use_upper: Include uppercase letters
        use_lower: Include lowercase letters
        use_digits: Include digits
        use_symbols: Include special symbols
    
    Returns:
        A randomly generated password string
    """
    charset = ""
    required_chars: List[str] = []
    
    if use_lower:
        charset += string.ascii_lowercase
        required_chars.append(secrets.choice(string.ascii_lowercase))
    if use_upper:
        charset += string.ascii_uppercase
        required_chars.append(secrets.choice(string.ascii_uppercase))
    if use_digits:
        charset += string.digits
        required_chars.append(secrets.choice(string.digits))
    if use_symbols:
        symbols = "!@#$%^&*()-_=+[]{}|;:,.<>?"
        charset += symbols
        required_chars.append(secrets.choice(symbols))
    
    if not charset:
        raise ValueError("At least one character set must be enabled")
    
    if length < len(required_chars):
        raise ValueError(f"Length must be at least {len(required_chars)}")
    
    password = required_chars[:]
    for _ in range(length - len(required_chars)):
        password.append(secrets.choice(charset))
    
    secrets.SystemRandom().shuffle(password)
    return "".join(password)


def calculate_entropy(password: str) -> float:
    """Calculate Shannon entropy of a password in bits."""
    pool_size = 0
    if any(c in string.ascii_lowercase for c in password):
        pool_size += 26
    if any(c in string.ascii_uppercase for c in password):
        pool_size += 26
    if any(c in string.digits for c in password):
        pool_size += 10
    if any(c in "!@#$%^&*()-_=+[]{}|;:,.<>?" for c in password):
        pool_size += 25
    
    return len(password) * (pool_size.bit_length() - 1)


def main() -> None:
    """CLI entry point for password generation."""
    parser = argparse.ArgumentParser(description="Generate secure random passwords")
    parser.add_argument("-l", "--length", type=int, default=16, help="Password length")
    parser.add_argument("-n", "--count", type=int, default=1, help="Number of passwords")
    parser.add_argument("--no-upper", action="store_true", help="Exclude uppercase")
    parser.add_argument("--no-lower", action="store_true", help="Exclude lowercase")
    parser.add_argument("--no-digits", action="store_true", help="Exclude digits")
    parser.add_argument("--no-symbols", action="store_true", help="Exclude symbols")
    
    args = parser.parse_args()
    
    for i in range(args.count):
        pwd = generate_password(
            length=args.length,
            use_upper=not args.no_upper,
            use_lower=not args.no_lower,
            use_digits=not args.no_digits,
            use_symbols=not args.no_symbols
        )
        entropy = calculate_entropy(pwd)
        print(f"Password {i+1}: {pwd}")
        print(f"Entropy: ~{entropy:.0f} bits
")


if __name__ == "__main__":
    main()
