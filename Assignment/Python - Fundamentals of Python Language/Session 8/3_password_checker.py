# Add a strength rating to 'password_checker.py' using if-elif-else: 'Strong' if the length is 8 or more and every one of the four counts is at least 1, 'Medium' if the length is 6 or more with at least one digit and one letter, otherwise 'Weak'. Test with 'Tops@2026', 'tops2026' and 'abcde'.

# Variables for count
digit_count = upper_count = lower_count = special_count = 0
length = 0
strength = None

# Password input
password = input("Enter a password: ")

# Password charcter counting
for ch in password:
    if ch.isdigit():
        digit_count += 1
    elif ch.isupper():
        upper_count += 1
    elif ch.islower():
        lower_count += 1
    else:
        special_count += 1

# Find strength rating
length = len(password)
if length >= 8 and digit_count >= 1 and upper_count >= 1 and lower_count >= 1 and special_count >= 1:
    strength = "Strong"
elif length >= 6 and digit_count >= 1 and (upper_count >= 1 or lower_count >= 1):
    strength = "Medium"
else:
    strength = "Weak"

# Password analysis output
print("==== PASSWORD ANALYSIS ====")
print(f"Password length: {length}")
print(f"Password first character: {password[0]}")
print(f"Password last character: {password[-1]}")
print(f"Password in backwards: {password[::-1]}")
print()
print(f"Total digits: {digit_count}")
print(f"Total uppercase letters: {upper_count}")
print(f"Total lowercase letters: {lower_count}")
print(f"Total special characters: {special_count}")
print()
print(f"Password strength: {strength}")