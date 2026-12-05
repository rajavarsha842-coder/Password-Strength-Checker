
password = input("Enter your password: ")

length = len(password)
uppercase = any(char.isupper() for char in password)
lowercase = any(char.islower() for char in password)
number = any(char.isdigit() for char in password)
special = any(not char.isalnum() for char in password)

score = 0

if length >= 8:
    score += 1
if uppercase:
    score += 1
if lowercase:
    score += 1
if number:
    score += 1
if special:
    score += 1

print("\nPassword Analysis")
print("Length:", length)
print("Uppercase:", uppercase)
print("Lowercase:", lowercase)
print("Number:", number)
print("Special Character:", special)

if score <= 2:
    print("Strength: Weak")
elif score <= 4:
    print("Strength: Medium")
else:
    print("Strength: Strong")

if length < 8:
    print("Feedback: Use at least 8 characters.")
if not uppercase:
    print("Feedback: Add an uppercase letter.")
if not lowercase:
    print("Feedback: Add a lowercase letter.")
if not number:
    print("Feedback: Add a number.")
if not special:
    print("Feedback: Add a special character.")
