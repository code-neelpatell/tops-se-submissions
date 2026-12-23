# Write 'password_checker.py' that asks for a password and prints its length with `len()`, its first character, its last character using index -1, and the password written backwards using slicing. Test with 'Tops@2026'. Hint: The slice `text[::-1]` reverses a string.

# User input
password = input("Enter a password: ")

# Password input operations
print(f"Password length: {len(password)}")
print(f"Password first character: {password[0]}")
print(f"Password last character: {password[-1]}")
print(f"Password in backwards: {password[::-1]}")