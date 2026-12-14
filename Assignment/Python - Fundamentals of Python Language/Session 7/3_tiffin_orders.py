# Add a kitchen capacity limit of 20 tiffins to 'tiffin_orders.py': as soon as the running total of tiffins reaches or goes above 20, print 'Kitchen full' and leave the loop with `break`. Test with three orders of 8, 7 and 9 tiffins on plan 1.

# Variable storing tiffin plans menu
tiffin_total = 0
total_bill = 0
kitchen_capacity = 20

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

    # Check if order can be processed or not
    if (tiffin_total + tiffin_count) > kitchen_capacity:
        print("Sorry, We can't prepare your order. Our kitchen is full.")
        break
    
    # Calculations
    total_bill += (tiffin_count * tiffin_price)
    tiffin_total += tiffin_count

    print()

# Print output
print()
print(f"Total tiffins ordered: {tiffin_total}.")
print(f"Total bill: ₹{total_bill}.")
