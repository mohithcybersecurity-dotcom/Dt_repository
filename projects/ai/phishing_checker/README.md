# Phishing Keyword Checker

A command-line Python program that scans pasted email text for common warning signs of phishing and gives a simple risk rating: Low, Medium, or High.

This is an **AI-assisted project**. See [AI_DISCLOSURE.md](AI_DISCLOSURE.md) for how AI tools were used and how the results were checked.

## Why it matters

Phishing emails try to trick people into giving away passwords, bank details, or one-time codes. Many follow the same patterns: urgent deadlines, requests for sensitive information, threats, prizes, and suspicious links. Learning to spot these patterns is a basic cybersecurity skill.

## Files

- `phishing_checker.py`: the program.
- `AI_DISCLOSURE.md`: what AI help was used and how it was checked.

## Requirements

- Python 3 (written for Python 3.14.4; also checked on Python 3.13)

## How to run

In your terminal, go to the project folder and run:

```
python3 phishing_checker.py
```

Paste the email text, then type `END` on its own line. The program prints a risk level and the warning signs it found. Answer `y` to check another email, or `n` to quit.

## What it checks

| Warning sign | Points |
|---|---|
| Urgent deadlines (for example "within 24 hours") | 2 |
| Requests for passwords, OTPs, or card details | 3 |
| Threats or claims of a problem with the account | 2 |
| Prizes, refunds, or rewards | 2 |
| Generic greetings (for example "Dear customer") | 1 |
| Link that uses a raw IP address | 3 per link |
| Link that uses a URL shortener | 2 per link |
| Link that is not encrypted (`http://`) | 1 per link |

Total points: 0 to 1 is **Low**, 2 to 4 is **Medium**, and 5 or more is **High**.

Phrases are matched as whole words, so `otp` does not match inside a word such as `hotpot`.

## Sample output

Input (pasted, then `END`):

```
Dear customer,
Your account will be suspended within 24 hours.
Verify your account at http://192.168.4.10/login and enter your password.
END
```

Output:

```
Risk level: High (score 9)
Warning signs found:
  - Creates urgency: found "within 24 hours"
  - Asks for sensitive information: found "password"
  - Uses a generic greeting: found "dear customer"
  - Link uses a raw IP address: http://192.168.4.10/login
```

## Limitations

- It looks for patterns, not meaning. A real email can use these words, and a phishing email can avoid them.
- A Low rating does not mean an email is safe.
- Keyword lists are short and written for learning. Real email filters use far larger datasets and machine learning.
- Always check unexpected emails through the official website or app, not through the links in the email.

## What I learned

- Using lists of tuples to organize rules, and loops to apply them.
- Using regular expressions for whole-word matching and for finding links.
- Parsing a URL with `urlparse` to check its domain safely.
- Writing a program that explains its result rather than only giving a number.
