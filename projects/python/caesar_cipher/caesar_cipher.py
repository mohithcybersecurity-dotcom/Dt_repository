"""
Caesar Cipher Tool

Encrypts and decrypts text by shifting each letter a fixed number of places
in the alphabet. Letters keep their case, and numbers and symbols are unchanged.

This cipher is for learning only. It is easy to break and must never be used
to protect real information.
"""

import string

ALPHABET = string.ascii_lowercase


def shift_text(text, shift):
    """Shift every letter in text by shift places, wrapping from z back to a."""
    result = []
    for char in text:
        if char.isalpha():
            base = ord("a") if char.islower() else ord("A")
            offset = (ord(char) - base + shift) % 26
            result.append(chr(base + offset))
        else:
            result.append(char)
    return "".join(result)


def encrypt(text, shift):
    """Encrypt text with the given shift (1 to 25)."""
    return shift_text(text, shift)


def decrypt(text, shift):
    """Decrypt text by shifting in the opposite direction."""
    return shift_text(text, -shift)


def ask_shift():
    """Ask the user for a shift value until a valid number from 1 to 25 is entered."""
    while True:
        value = input("Enter a shift from 1 to 25: ").strip()
        if value.isdigit() and 1 <= int(value) <= 25:
            return int(value)
        print("Please enter a whole number from 1 to 25.")


def main():
    print("=== Caesar Cipher Tool ===")
    print("Choose an option:")
    print("  1. Encrypt a message")
    print("  2. Decrypt a message")
    print("  3. Quit")

    while True:
        choice = input("\nYour choice (1, 2 or 3): ").strip()

        if choice == "1":
            message = input("Enter the message to encrypt: ")
            shift = ask_shift()
            print("Encrypted:", encrypt(message, shift))

        elif choice == "2":
            message = input("Enter the message to decrypt: ")
            shift = ask_shift()
            print("Decrypted:", decrypt(message, shift))

        elif choice == "3":
            print("Goodbye.")
            break

        else:
            print("Please enter 1, 2 or 3.")


if __name__ == "__main__":
    main()
