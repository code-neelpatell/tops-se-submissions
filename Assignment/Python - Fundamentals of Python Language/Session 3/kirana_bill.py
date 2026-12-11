# Create variables
customer_name = input("Enter customer name: ")
item_name = input("Enter item name: ")
item_qty = int(input("Enter item qty: "))
item_price_per_unit = float(input("Enter item price (per unit): ₹"))

# Calculations
item_amount = item_qty * item_price_per_unit
GST_percent = 5
GST_amount = (item_amount * GST_percent) / 100
final_total = item_amount + GST_amount  

# Print bill
print("    \"PARESH PROVISION STORES\"    ")
print("=================================")
print("Customer:\t" + customer_name)
print("Item:\t" + item_name)
print("Quantity:\t" + str(item_qty), end="\n\n")
print("---------------------------------")
print("Item Amount:\t₹" + str(item_amount))
print("GST (" + str(GST_amount) + "):\t₹" + str(GST_amount))
print("Final Total:\t₹" + str(final_total))
print("Whole Rupees:\t₹" + str(int(final_total)))
print("=================================")

# Output 1:
#     "PARESH PROVISION STORES"    
# =================================
# Customer:       Rahul
# Item:   Rice
# Quantity:       4

# ---------------------------------
# Item Amount:    ₹182.0
# GST (9.1):      ₹9.1
# Final Total:    ₹191.1
# Whole Rupees:   ₹191
# =================================

# Output: 2
#     "PARESH PROVISION STORES"    
# =================================
# Customer:       Amit
# Item:   Sugar
# Quantity:       2

# ---------------------------------
# Item Amount:    ₹300.0
# GST (15.0):     ₹15.0
# Final Total:    ₹315.0
# Whole Rupees:   ₹315
# =================================