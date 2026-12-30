# Checks a password against five simple rules
password = input("Enter a test password: ")

rules = {
    "Use at least 12 characters": len(password) >= 12,
    "Add an uppercase letter": any(c.isupper() for c in password),
    "Add a lowercase letter": any(c.islower() for c in password),
    "Add a number": any(c.isdigit() for c in password),
    "Add a symbol": any(not c.isalnum() and not c.isspace() for c in password),
}

score = sum(rules.values())
rating = "Strong" if score == 5 else "Medium" if score >= 3 else "Weak"
print(f"Strength: {rating} ({score}/5)")

for tip, passed in rules.items():
    if not passed:
        print("-", tip)