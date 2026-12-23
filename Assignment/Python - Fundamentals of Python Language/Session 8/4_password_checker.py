# Finish 'password_checker.py' by printing a masked version that keeps the first 2 and last 2 characters and replaces the middle with stars, so 'Tops@2026' shows as 'To*****26'. Run the program for 'Tops@2026', 'tops2026' and 'abcde', and paste the outputs as a comment at the end of the file. Hint: Repeat a star with `"*" * 5`; use slices for the first and last 2 characters.

# Variables for count
digit_count = upper_count = lower_count = special_count = 0
length = 0
strength = None
masked_password = None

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

# Create masked version of password
masked_password = password[0:2] + ("*" * (length-4)) + password[-2:]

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
print(f"Masked version: {masked_password}")

# Output:
# Enter a password: Tops@2026
# ==== PASSWORD ANALYSIS ====
# Password length: 9
# Password first character: T
# Password last character: 6
# Password in backwards: 6202@spoT

# Total digits: 4
# Total uppercase letters: 1
# Total lowercase letters: 3
# Total special characters: 1

# Password strength: Strong
# Masked version: To*****26


# Enter a password: tops2026
# ==== PASSWORD ANALYSIS ====
# Password length: 8
# Password first character: t
# Password last character: 6
# Password in backwards: 6202spot

# Total digits: 4
# Total uppercase letters: 0
# Total lowercase letters: 4
# Total special characters: 0

# Password strength: Medium
# Masked version: to****26


# Enter a password: abcde
# ==== PASSWORD ANALYSIS ====
# Password length: 5
# Password first character: a
# Password last character: e
# Password in backwards: edcba

# Total digits: 0
# Total uppercase letters: 0
# Total lowercase letters: 5
# Total special characters: 0

# Password strength: Weak
# Masked version: ab*de