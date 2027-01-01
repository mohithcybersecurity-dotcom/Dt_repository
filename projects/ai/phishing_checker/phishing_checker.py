"""
Phishing Keyword Checker

Scans pasted email text for common warning signs of phishing, such as urgent
language, requests for passwords, suspicious links, and generic greetings.
It gives a simple risk rating and lists the reasons it found.

This is a learning tool. It looks for patterns only, so a result is a hint,
not proof. Always verify an email through an official channel before acting.
"""

import re
from urllib.parse import urlparse

# Each rule: (description, points, list of phrases to look for)
PHRASE_RULES = [
    ("Creates urgency", 2, [
        "urgent", "immediately", "within 24 hours", "act now",
        "account will be suspended", "account will be closed", "final warning",
        "expires today", "last chance",
    ]),
    ("Asks for sensitive information", 3, [
        "password", "otp", "one-time password", "pin number", "bank account",
        "card number", "cvv", "verify your account", "confirm your details",
        "social security", "aadhaar", "date of birth",
    ]),
    ("Makes a threat or claims a problem", 2, [
        "unauthorized", "suspicious activity", "has been blocked", "legal action",
        "your account has been", "security alert", "unusual sign-in",
    ]),
    ("Offers a reward or money", 2, [
        "you have won", "lottery", "prize", "refund", "free gift",
        "claim your reward", "inheritance",
    ]),
    ("Uses a generic greeting", 1, [
        "dear customer", "dear user", "dear account holder", "dear sir/madam",
    ]),
]

# Shorteners and common tricks that hide the real destination of a link.
SHORTENER_DOMAINS = ["bit.ly", "tinyurl.com", "goo.gl", "t.co", "ow.ly", "is.gd"]

URL_PATTERN = re.compile(r"https?://[^\s<>\"']+", re.IGNORECASE)
IP_URL_PATTERN = re.compile(r"https?://\d{1,3}(\.\d{1,3}){3}", re.IGNORECASE)


def contains_phrase(lowered_text, phrase):
    """Check for the phrase as whole words, so 'otp' does not match inside 'hotpot'."""
    return re.search(r"\b" + re.escape(phrase) + r"\b", lowered_text) is not None


def check_phrases(text):
    """Return (points, reasons) for keyword and phrase rules."""
    lowered = text.lower()
    points = 0
    reasons = []
    for description, weight, phrases in PHRASE_RULES:
        found = [p for p in phrases if contains_phrase(lowered, p)]
        if found:
            points += weight
            reasons.append(f"{description}: found \"{found[0]}\"")
    return points, reasons


def check_links(text):
    """Return (points, reasons) for suspicious links."""
    points = 0
    reasons = []
    urls = URL_PATTERN.findall(text)

    for url in urls:
        if IP_URL_PATTERN.match(url):
            points += 3
            reasons.append(f"Link uses a raw IP address: {url}")
        elif urlparse(url).hostname and any(
            urlparse(url).hostname == d or urlparse(url).hostname.endswith("." + d)
            for d in SHORTENER_DOMAINS
        ):
            points += 2
            reasons.append(f"Link uses a shortened address that hides the destination: {url}")
        elif url.lower().startswith("http://"):
            points += 1
            reasons.append(f"Link is not encrypted (http instead of https): {url}")

    return points, reasons


def rate(points):
    """Turn the total points into a risk level."""
    if points <= 1:
        return "Low"
    if points <= 4:
        return "Medium"
    return "High"


def analyse(text):
    """Analyse an email and return (risk_level, points, reasons)."""
    phrase_points, phrase_reasons = check_phrases(text)
    link_points, link_reasons = check_links(text)
    total = phrase_points + link_points
    return rate(total), total, phrase_reasons + link_reasons


def read_email():
    """Read email text from the user until a line containing only END is entered."""
    print("Paste the email text below. Type END on its own line when finished.")
    lines = []
    while True:
        line = input()
        if line.strip().upper() == "END":
            break
        lines.append(line)
    return "\n".join(lines)


def main():
    print("=== Phishing Keyword Checker ===")
    print("This tool looks for warning signs only. Always verify emails through official channels.\n")

    while True:
        email_text = read_email()
        if not email_text.strip():
            print("No text entered.\n")
        else:
            level, points, reasons = analyse(email_text)
            print(f"\nRisk level: {level} (score {points})")
            if reasons:
                print("Warning signs found:")
                for reason in reasons:
                    print(f"  - {reason}")
            else:
                print("No common warning signs found. This does not guarantee the email is safe.")
            print()

        again = input("Check another email? (y/n): ").strip().lower()
        if again != "y":
            print("Goodbye.")
            break
        print()


if __name__ == "__main__":
    main()
