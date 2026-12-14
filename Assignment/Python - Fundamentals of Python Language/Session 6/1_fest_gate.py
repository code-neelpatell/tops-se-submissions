# Write 'fest_gate.py' that uses a while loop to keep asking for visitor names at the gate of a fictional college fest until the user types 'done', then prints how many visitors entered, not counting 'done'. Hint: Ask for the first name before the loop and ask again at the end of each round. Constraint: Do not use break; it is taught later.

# Display welcome message
print("==== WELCOME TO LJ ANNUAL FEST ====")

# Get visitor name
visitor_name = input("Enter visitor name: ")
visitor_count = 0 

while visitor_name.lower() != "done":
    visitor_count += 1
    visitor_name = input("Enter visitor name: ")

print(f"\nTotal visitors entered: {visitor_count}")
