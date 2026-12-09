name = "Neel Patel"
age = 25
monthly_fee = 1200
plan_months = 6
city = "Ahmedabad"
is_active = False
# New variables
registration_fee = 500
amount_payable = (monthly_fee * plan_months) + registration_fee

# Print values
print("-----------------------")
print("BeFIT GYM - Member Info")
print("-----------------------")
print(f"Name: {name}")
print(f"Age: {age} years")
print(f"Monthly Fee: ₹{monthly_fee}")
print(f"Plan Months: {plan_months} months")
print(f"Amount Payable: ₹{amount_payable}") # New line added
print(f"City: {city}")
print(f"Status:", "Active" if is_active else "Not Active")