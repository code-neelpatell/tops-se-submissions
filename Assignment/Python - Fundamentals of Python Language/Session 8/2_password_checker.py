# Extend 'password_checker.py' with a for loop over the password that counts digits, uppercase letters, lowercase letters and special characters (anything else), using `isdigit()`, `isupper()` and `islower()`. For 'Tops@2026' the counts must be 4, 1, 3 and 1. Print all four counts.

# Variables for count
digit_count = upper_count = lower_count = special_count = 0

# User input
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

# Password analysis output
print("==== PASSWORD ANALYSIS ====")
print(f"Password length: {len(password)}")
print(f"Password first character: {password[0]}")
print(f"Password last character: {password[-1]}")
print(f"Password in backwards: {password[::-1]}")
print()
print(f"Total digits: {digit_count}")
print(f"Total uppercase letters: {upper_count}")
print(f"Total lowercase letters: {lower_count}")
print(f"Total special characters: {special_count}")