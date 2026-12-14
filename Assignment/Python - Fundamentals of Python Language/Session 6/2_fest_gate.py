# Add a volunteer code check at the start of 'fest_gate.py': give 3 attempts to enter the secret code 'FEST26' using a while loop with an `attempts` counter, and print 'Gate unlocked' or 'Locked after 3 wrong attempts'. Hint: Keep a flag `unlocked = False` and stop the loop when it becomes True or attempts reach 3. Constraint: Do not use break.

# Display welcome message
print("==== WELCOME TO LJ ANNUAL FEST ====")

# Volunteer varification
unlocked = False
attempts = 3
while attempts > 0 and not unlocked:
    unlock_code = input("Enter volunteer code: ")
    if unlock_code == "FEST26":
        unlocked = True
    else:
        attempts -= 1
        print(f"You have {attempts} attempts left!")

# Visitors counter
if unlocked:
    print("Gate access granted.", end="\n\n")
    visitor_name = input("Enter visitor name: ")
    visitor_count = 0 

    while visitor_name.lower() != "done":
        visitor_count += 1
        visitor_name = input("Enter visitor name: ")

    print(f"\nTotal visitors entered: {visitor_count}")
else:
    print("Gate access denied!")