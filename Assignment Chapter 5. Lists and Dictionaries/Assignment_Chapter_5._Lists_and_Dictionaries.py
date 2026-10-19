"""Assignment: Convert Base-32 Number to Octal Using Dictionaries
Course: CIT-104

Description:
    Converts a Base-32 number (digits '0'-'9' and 'A'-'V') into its Octal (Base-8)
    equivalent using Python dictionaries for digit lookup operations.

Features:
    - Interactive prompt when no CLI arguments provided.
    - CLI support for converting one or more Base-32 values as arguments.
    - File input support via --file PATH (converts each non-empty line).
    - Unit-testable functions with clear error handling.
"""
from typing import Tuple, Dict, Iterable
import argparse
import sys
import os


def build_base32_map() -> Dict[str, int]:
    """Build a dictionary mapping Base-32 characters ('0'-'9', 'A'-'V') to decimal values."""
    b32_digits = "0123456789ABCDEFGHIJKLMNOPQRSTUV"
    return {char: index for index, char in enumerate(b32_digits)}


def build_octal_map() -> Dict[int, str]:
    """Build a dictionary mapping integer remainders (0-7) to octal string characters."""
    return {i: str(i) for i in range(8)}


def base32_to_decimal(b32_str: str, b32_dict: Dict[str, int]) -> int:
    """Converts a Base-32 string to an integer decimal value using a dictionary lookup.

    Raises:
        ValueError: if b32_str contains an invalid Base-32 character.
    """
    decimal_val = 0
    for char in b32_str:
        if char not in b32_dict:
            raise ValueError(f"Invalid Base-32 digit: '{char}'")
        decimal_val = decimal_val * 32 + b32_dict[char]
    return decimal_val


def decimal_to_octal(decimal_val: int, oct_dict: Dict[int, str]) -> str:
    """Converts a decimal integer to an octal string using a dictionary lookup."""
    if decimal_val == 0:
        return "0"
    octal_digits = []
    while decimal_val > 0:
        remainder = decimal_val % 8
        octal_digits.append(oct_dict[remainder])
        decimal_val //= 8
    return "".join(reversed(octal_digits))


def convert_base32_to_octal(b32_input: str) -> Tuple[int, str]:
    """Helper that converts a Base-32 string to a (decimal, octal) tuple.

    Input will be stripped and uppercased before processing.
    """
    if not isinstance(b32_input, str):
        raise TypeError("Input must be a string.")
    s = b32_input.strip().upper()
    if s == "":
        raise ValueError("Input cannot be empty.")
    b32 = build_base32_map()
    oct_map = build_octal_map()
    decimal_val = base32_to_decimal(s, b32)
    octal_val = decimal_to_octal(decimal_val, oct_map)
    return decimal_val, octal_val


def process_lines(lines: Iterable[str]) -> None:
    """Process multiple input lines and print results for each non-empty line."""
    for raw in lines:
        s = raw.strip()
        if not s:
            continue
        try:
            dec, octal = convert_base32_to_octal(s)
            print(f"Base-32 Input: {s}  ->  Decimal: {dec}  ->  Octal: {octal}")
        except ValueError as e:
            print(f"Error for input '{s}': {e}", file=sys.stderr)


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="Convert Base-32 numbers (0-9, A-V) to Octal (base-8).")
    parser.add_argument("values", nargs="*", help="One or more Base-32 values to convert.")
    parser.add_argument("--file", "-f", help="Path to a file with Base-32 values (one per line).")
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    if args.file:
        path = args.file
        if not os.path.exists(path):
            print(f"Error: File not found: {path}", file=sys.stderr)
            return 2
        try:
            with open(path, "r", encoding="utf-8") as fh:
                lines = fh.readlines()
            process_lines(lines)
        except OSError as e:
            print(f"Error reading file: {e}", file=sys.stderr)
            return 2
        return 0

    if args.values:
        process_lines(args.values)
        return 0

    # Interactive mode
    print("--- Base-32 to Octal Converter (interactive) ---")
    try:
        user_input = input("Enter a Base-32 number (digits 0-9, A-V), or blank to exit: ").strip()
    except (EOFError, KeyboardInterrupt):
        print()  # newline
        return 0

    if not user_input:
        print("No input provided; exiting.")
        return 0

    try:
        dec, octal = convert_base32_to_octal(user_input)
        print(f"\nBase-32 Input: {user_input.strip()}") 
        print(f"Decimal Value: {dec}")
        print(f"Octal Output: {octal}")
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
