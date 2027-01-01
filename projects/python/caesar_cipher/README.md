# Caesar Cipher Tool

A command-line Python program that encrypts and decrypts text with the Caesar cipher, one of the oldest encryption methods. Each letter is shifted a fixed number of places in the alphabet.

## Why it matters

The Caesar cipher is named after Julius Caesar, who is said to have used it. It is not secure today, and it is useful for learning the basics of encryption, such as how a key works and why simple methods can be broken.

## Files

- `caesar_cipher.py`: the program.

## Requirements

- Python 3 (written for Python 3.14.4; also checked on Python 3.13)

## How to run

In your terminal, go to the project folder and run:

```
python3 caesar_cipher.py
```

Choose option 1 to encrypt, option 2 to decrypt, or option 3 to quit. Enter a shift from 1 to 25. Decrypting needs the same shift that was used to encrypt.

## How it works

- Each letter moves forward by the shift. With a shift of 3, `A` becomes `D` and `z` becomes `c`.
- The alphabet wraps around, so `z` shifted by 1 becomes `a`.
- Uppercase and lowercase letters stay the same case.
- Numbers, spaces, and symbols are not changed.
- Decryption moves each letter backward by the same shift.

## Sample output

The following run encrypts a message with shift 3, then decrypts the result:

```
=== Caesar Cipher Tool ===
Choose an option:
  1. Encrypt a message
  2. Decrypt a message
  3. Quit

Your choice (1, 2 or 3): Enter the message to encrypt: Enter a shift from 1 to 25: Encrypted: Khoor, Zruog!

Your choice (1, 2 or 3): Enter the message to decrypt: Enter a shift from 1 to 25: Decrypted: Hello, World!

Your choice (1, 2 or 3): Goodbye.
```

## Security notes

- This cipher is for learning only. Anyone can try all 25 shifts in seconds, and letter patterns in the text (such as common letters like `e`) make the message easy to break.
- Never use the Caesar cipher to protect real passwords, personal data, or private messages. Modern tools use far stronger algorithms such as AES.

## What I learned

- Using the `%` (modulo) operator to wrap around the alphabet.
- Converting characters to numbers with `ord()` and back with `chr()`.
- Writing functions that do one job each, such as `encrypt` and `decrypt`.
- Checking user input in a loop until it is valid.
