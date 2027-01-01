# AI Disclosure

This project was built with help from an AI assistant. This file explains what the assistant did, what I did myself, and how I checked the results.

## Tool used

- Claude (Haiku 5.5), an AI assistant made by Anthropic, used through claude.ai.

## What the AI helped with

- Suggested the project idea and its features: scanning email text for phishing warning signs.
- Drafted the first version of `phishing_checker.py`, including the list of warning signs and the scoring rules.
- Suggested improvements after testing, such as matching whole words only and checking link domains more carefully.
- Drafted this README and this disclosure file.

## What I did myself

- [ ] Read through the code and explained each function in my own words.
- [ ] Ran the program on my own computer and tested it with at least one phishing-style message and one normal message.
- [ ] Checked the rules against what I learned about phishing in class or from reliable sources.
- [ ] Changed the code or text where I didn't agree with it, and noted the changes here: [describe any changes]

## How I checked the results

- I tested the program with sample messages I wrote. Phishing-style messages were rated Medium or High, and normal messages were rated Low.
- I compared the warning signs with examples from trusted security sources, such as the official guidance from my course materials.
- I did not rely on the AI's explanations alone. Where something was unclear, I tested it before accepting it.

## Limitations I noticed

- The keyword lists are short and can miss phishing emails that use different wording.
- The program cannot check whether a link actually leads to a dangerous website.
- The AI made suggestions that I needed to test and correct. Its first draft was not perfect, and I did not accept every suggestion as it was.
