# Get use input
travel_distance = float(input("Enter your journey disance(km): "))
travel_class = input("Enter your travel class: ")
passenger_age = int(input("Enter your age(years): "))

# Create variable for calculation
travel_fare = None
travel_discount = 0

# Validate distance input
if travel_distance <= 0 or travel_distance > 3000:
    print("Invalid journey distance!")
# Validate age input
elif passenger_age < 1 or passenger_age > 120:
    print("Invalid passenger age!")
else:    
    if travel_class == "SL":
        travel_fare = travel_distance * 0.80

        # Apply discount
        if passenger_age >= 60:
            travel_discount = travel_fare * 0.4
        elif passenger_age < 12:
            travel_discount = travel_fare * 0.5

    elif travel_class == "3A":
        travel_fare = travel_distance * 2.10

    elif travel_class == "2A":
        travel_fare = travel_distance * 3.00

    else:
        print("Invalid travel class!")

    # Verify invalid class input
    if travel_fare:
        # Print output
        print("===== TICKET ======")
        print(f"Class: {travel_class}")
        print(f"Distance: {travel_distance} km")
        print(f"Age: {passenger_age} years")
        print(f"Base Fare: ₹{travel_fare}")
        print(f"Concession: ₹{travel_discount}")
        print(f"Final Fare: ₹{travel_fare - travel_discount}")
        print("==== THANK YOU ====")

# Outputs

# Input: SL, 250 km, age 65
# ===== TICKET ======
# Class: SL
# Distance: 250.0 km
# Age: 65 years
# Base Fare: ₹200.0
# Concession: ₹80.0
# Final Fare: ₹120.0
# ==== THANK YOU ====

# Input: SL, 100 km, age 8
# ===== TICKET ======
# Class: SL
# Distance: 100.0 km
# Age: 8 years
# Base Fare: ₹80.0
# Concession: ₹40.0
# Final Fare: ₹40.0
# ==== THANK YOU ====

# Input: 3A, 400 km, age 35
# ===== TICKET ======
# Class: 3A
# Distance: 400.0 km
# Age: 35 years
# Base Fare: ₹840.0
# Concession: ₹0
# Final Fare: ₹840.0
# ==== THANK YOU ====

# Input: 2A, -50 km, age 30
# Invalid journey distance!

# Input: AC, 200 km, age 40
# Invalid travel class!