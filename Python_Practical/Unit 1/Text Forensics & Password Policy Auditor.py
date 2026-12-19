para = input("Paragraph: ")
pwd = input("Password: ")

words = para.split()
sentences = 0
counts = {"Upper": 0, "Lower": 0, "Digits": 0, "Spaces": 0, "Symbols": 0}

for ch in para:
    if ch in ".!?":
        sentences += 1
    if ch.isupper():
        counts["Upper"] += 1
    elif ch.islower():
        counts["Lower"] += 1
    elif ch.isdigit():
        counts["Digits"] += 1
    elif ch.isspace():
        counts["Spaces"] += 1
    else:
        counts["Symbols"] += 1

if sentences == 0 and words:
    sentences = 1

palindromes = []
reversed_words = []
masked = []

for w in words:
    clean = w.strip(".,!?;:")
    if len(clean) > 1 and clean.lower() == clean.lower()[::-1]:
        palindromes.append(clean)

    reversed_words.append(w[::-1])

    if "@" in clean:
        user, domain = clean.split("@", 1)
        masked.append(user[:2] + "***@" + domain)
    elif clean.isdigit() and len(clean) >= 7:
        masked.append("*" * (len(clean) - 4) + clean[-4:])
    else:
        masked.append(w)

print(f"\nWords: {len(words)} | Sentences: {sentences}")
print("Chars:", counts)
print("Palindromes:", palindromes)
print("Reversed:", " ".join(reversed_words))
print("Masked:", " ".join(masked))

has_upper = has_lower = has_digit = has_symbol = False
for ch in pwd:
    if ch.isupper():
        has_upper = True
    elif ch.islower():
        has_lower = True
    elif ch.isdigit():
        has_digit = True
    elif not ch.isspace():
        has_symbol = True

rules = [
    ("Length >= 10", len(pwd) >= 10),
    ("Mixed Case", has_upper and has_lower),
    ("Digit", has_digit),
    ("Symbol", has_symbol),
    ("No Spaces", " " not in pwd),
]

score = 0
print("\nPassword Audit:")
for name, passed in rules:
    score += int(passed)
    print(f"- {name}: {'Pass' if passed else 'Fail'}")

print(f"Strength Score: {score}/5")