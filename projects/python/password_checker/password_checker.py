"""
Password Strength Checker

Rates a password as Weak, Medium, or Strong and explains how to improve it.
The password is checked in memory only and is never saved or sent anywhere.
"""

import getpass

COMMON_PASSWORDS = {
    "password", "123456", "12345678", "123456789", "qwerty",
    "abc123", "letmein", "welcome", "admin", "iloveyou",
    "password1", "111111", "monkey", "dragon", "football",
}

SEQUENCES = ["abcdefghijklmnopqrstuvwxyz", "0123456789", "qwertyuiop"]


def has_sequence(password, length=3):
    """Return True if the password contains a run of 3+ keyboard or alphabet characters in order."""
    lowered = password.lower()
    for seq in SEQUENCES:
        for i in range(len(seq) - length + 1):
            if seq[i:i + length] in lowered:
                return True
    return False


def has_repeats(password):
    """Return True if the same character repeats three or more times in a row (e.g. 'aaa')."""
    return any(password[i] == password[i + 1] == password[i + 2] for i in range(len(password) - 2))


def check_password(password):
    """
    Score a password from 0 to 6 and return (label, score, suggestions).

    Points:
      +1 length of 8 or more
      +1 length of 12 or more
      +1 contains lowercase letters
      +1 contains uppercase letters
      +1 contains digits
      +1 contains symbols
    Penalties reduce the score when the password is a common one,
    contains a simple sequence, or has repeated characters.
    """
    suggestions = []
    score = 0

    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")

    if len(password) >= 12:
        score += 1
    else:
        suggestions.append("Use 12 or more characters for better protection.")

    if any(c.islower() for c in password):
        score += 1
    else:
        suggestions.append("Add lowercase letters (a-z).")

    if any(c.isupper() for c in password):
        score += 1
    else:
        suggestions.append("Add uppercase letters (A-Z).")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        suggestions.append("Add numbers (0-9).")

    if any(not c.isalnum() for c in password):
        score += 1
    else:
        suggestions.append("Add symbols such as ! @ # $ %.")

    if password.lower() in COMMON_PASSWORDS:
        score = 0
        suggestions.insert(0, "This is a very common password. Choose something unique.")

    if has_sequence(password):
        score = max(score - 2, 0)
        suggestions.append("Avoid simple sequences such as 'abc' or '123'.")

    if has_repeats(password):
        score = max(score - 1, 0)
        suggestions.append("Avoid repeating the same character three times in a row.")

    if score <= 2:
        label = "Weak"
    elif score <= 4:
        label = "Medium"
    else:
        label = "Strong"

    return label, score, suggestions


def main():
    print("=== Password Strength Checker ===")
    print("Your password is hidden as you type and is not saved.")
    print("Press Enter without typing anything to quit.\n")

    while True:
        password = getpass.getpass("Enter a password to check: ")
        if password == "":
            print("Goodbye.")
            break

        label, score, suggestions = check_password(password)
        print(f"\nStrength: {label} (score {score} of 6)")

        if suggestions:
            print("Suggestions:")
            for tip in suggestions:
                print(f"  - {tip}")
        else:
            print("Looks good. Remember to use a different password for each account.")
        print()


if __name__ == "__main__":
    main()
