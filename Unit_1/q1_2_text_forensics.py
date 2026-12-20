# Name: Prashant | Roll No: 10995 | Unit: 1 | Question: 1.2
# Text Forensics & Password Policy Auditor

text = input("Enter a multi-word paragraph: ")
password = input("Enter a candidate password: ")

words = [w.strip(".,!?;:\"'()") for w in text.split()]
words = [w for w in words if w]
sentences = sum(text.count(p) for p in ".!?") or 1

upper = lower = digits = special = spaces = 0
for ch in text:
    if ch.isupper(): upper += 1
    elif ch.islower(): lower += 1
    elif ch.isdigit(): digits += 1
    elif ch.isspace(): spaces += 1
    else: special += 1

palins = sorted({w.lower() for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]})
reversed_words = " ".join(w[::-1] for w in words)

def mask(token):
    if "@" in token:                       # email: a***@domain
        local, _, domain = token.partition("@")
        return local[:1] + "*" * (len(local) - 1) + "@" + domain
    if token.isdigit() and len(token) >= 10:   # phone: ******1234
        return "*" * (len(token) - 4) + token[-4:]
    return token

masked = " ".join(mask(t.strip(",;")) for t in text.split())

print("\n========== TEXT REPORT ==========")
print(f"Word count      : {len(words)}")
print(f"Sentence count  : {sentences}")
print(f"Uppercase       : {upper}")
print(f"Lowercase       : {lower}")
print(f"Digits          : {digits}")
print(f"Special symbols : {special}")
print(f"Spaces          : {spaces}")
print(f"Palindrome words: {', '.join(palins) if palins else 'None'}")
print(f"Reversed words  : {reversed_words}")
print(f"Masked preview  : {masked}")

rules = {
    "Length >= 10": len(password) >= 10,
    "Has upper and lower case": any(c.isupper() for c in password) and any(c.islower() for c in password),
    "Has a digit": any(c.isdigit() for c in password),
    "Has a symbol": any(not c.isalnum() and not c.isspace() for c in password),
    "No spaces": " " not in password,
}
score = sum(rules.values())
print("\n====== PASSWORD AUDIT ======")
for rule, ok in rules.items():
    print(f"[{'PASS' if ok else 'FAIL'}] {rule}")
label = ["Very Weak", "Very Weak", "Weak", "Moderate", "Strong", "Very Strong"][score]
print(f"Strength score: {score}/5 ({label})")
