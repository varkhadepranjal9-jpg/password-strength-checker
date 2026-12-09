
password = input("Enter a password: ")

score = 0
tips = []

if len(password) >= 8:
    score += 1
else:
    tips.append("Use at least 8 characters")

if any(c.isupper() for c in password):
    score += 1
else:
    tips.append("Add an uppercase letter")

if any(c.islower() for c in password):
    score += 1
else:
    tips.append("Add a lowercase letter")

if any(c.isdigit() for c in password):
    score += 1
else:
    tips.append("Add a number")

if any(c in "!@#$%^&*()-_=+?" for c in password):
    score += 1
else:
    tips.append("Add a symbol like @ or #")

if score <= 2:
    print("Strength: Weak")
elif score <= 4:
    print("Strength: Medium")
else:
    print("Strength: Strong")

for tip in tips:
    print("-", tip)