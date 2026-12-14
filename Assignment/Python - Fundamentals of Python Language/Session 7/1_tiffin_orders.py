# Write 'tiffin_orders.py' that uses `while True` to keep taking orders for a fictional tiffin service (customer name, then number of tiffins) and uses `break` to stop when the customer name is typed as 'stop'. Print the total tiffins ordered at the end. Hint: Check for 'stop' straight after the name is typed, before asking for the number of tiffins.

tiffin_total = 0

# Display welcome message
print("==== WELCOME TO MARRY TIFFIN SERVICE ====")

# User input
while True:
    customer_name = input("Enter your name: ")

    # Check if need to stop the loop
    if customer_name == "stop":
        break
    tiffin_count = int(input("Number of tiffins: "))

    # Check if input is invalid
    if tiffin_count <= 0:
        print("Invalid input, Re-enter the record!")
        continue

    # Count total tiffins
    tiffin_total += tiffin_count
    print()

# Print output
print(f"\nTotal tiffins ordered: {tiffin_total}.")
