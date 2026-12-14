# Extend 'tiffin_orders.py' to ask for a plan number for each order: 1 Regular ₹60, 2 Jain ₹70, 3 Special ₹90. If the plan number is anything else, print an error and use `continue` so the order is not counted or billed. Keep a running bill and print it at the end.

# Variable storing tiffin plans menu
tiffin_total = 0
total_bill = 0
tiffin_plans_menu = """
Tiffin Plans:
1) Regular - ₹60
2) Jain    - ₹70
3) Special - ₹90"""

# Display welcome message
print("==== WELCOME TO MARRY TIFFIN SERVICE ====")

# Orders input
while True:
    customer_name = input("Enter your name: ")

    # Check if need to stop the loop
    if customer_name == "stop":
        break

    # Print tiffin plans menu
    print(tiffin_plans_menu)
    tiffin_plan = int(input("Select a plan: "))

    # Validate tiffin plan input
    if tiffin_plan == 1:
        tiffin_price = 60
    elif tiffin_plan == 2:
        tiffin_price = 70
    elif tiffin_plan == 3:
        tiffin_price = 90
    else:
        print("Invalid selection, Re-Enter your order!")
        continue

    tiffin_count = int(input("Number of tiffins: "))
    # Check if input is invalid
    if tiffin_count <= 0:
        print("Invalid selection, Re-Enter your order!")
        continue

    # Calculations
    total_bill += (tiffin_count * tiffin_price)
    tiffin_total += tiffin_count

    print()    

# Print output
print()
print(f"Total tiffins ordered: {tiffin_total}.")
print(f"Total bill: ₹{total_bill}.")
