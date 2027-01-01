# Password Strength Checker

A command-line Python program that rates a password as **Weak**, **Medium**, or **Strong** and suggests how to make it stronger.

## Why it matters

Weak passwords are one of the most common ways accounts get compromised. Checking password strength is a basic security habit, and this tool shows the rules behind a good password.

## Files

- `password_checker.py`: the program.

## Requirements

- Python 3 (written for Python 3.14.4; also checked on Python 3.13)

## How to run

In your terminal, go to the project folder and run:

```
python3 password_checker.py
```

Type a password and press Enter. The password is hidden while you type. Press Enter on an empty line to quit.

## How the score works

| Check | Points |
|---|---|
| At least 8 characters | 1 |
| At least 12 characters | 1 |
| Lowercase letters | 1 |
| Uppercase letters | 1 |
| Numbers | 1 |
| Symbols | 1 |

The score is reduced if the password is a common one (the score becomes 0), contains a simple sequence such as `abc` or `123` (-2), or repeats a character three times in a row such as `aaa` (-1).

Ratings: 0 to 2 is **Weak**, 3 to 4 is **Medium**, and 5 to 6 is **Strong**.

## Security notes

- The password is never saved to a file or sent over a network.
- The program uses `getpass`, so the password does not appear on screen.
- The common-password list is short and only for learning. Real password checkers use much larger lists.

## Sample output

```
=== Password Strength Checker ===
Your password is hidden as you type and is not saved.
Press Enter without typing anything to quit.

Enter a password to check:

Strength: Weak (score 1 of 6)
Suggestions:
  - Use at least 8 characters.
  - Use 12 or more characters for better protection.
  - Add uppercase letters (A-Z).
  - Add numbers (0-9).
  - Add symbols such as ! @ # $ %.
```

The password typed in the sample was `hello`. The program would display the masked characters as you type, but the password is not shown on screen.

## Known limitations

- Passwords that include a date or a common word (for example `Summer2027!`) can still score as Strong. Real checkers also check against large dictionaries of words and leaked passwords.
- The program checks a single password at a time and does not store results.

## What I learned

- Using functions to keep code organized.
- Checking character types with string methods such as `isupper()` and `isdigit()`.
- Using sets for fast lookups and loops for repeated input.
- Writing security-aware code that never stores sensitive data.
