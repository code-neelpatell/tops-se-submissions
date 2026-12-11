# Data variables
menu_items = ["Veg Sandwich", "Masala Dosa", "Pav Bhaji", "Chole Bhature", "Veg Biryani", "Idli Sambar", "Paneer Roll", "Aloo Paratha"]
item_prices = [45, 60, 35, 90, 100, 40, 55, 50]
canteen_name = "Fresh Food College Canteen"
offer_price = 10

# Counter variables
count = 0
total = 0
costly_count = 0
vowel_count = 0
space_count = 0

# Print menu
print("==== " + canteen_name +" ====")
for item in menu_items:
    count += 1
    print(str(count) + ". " + item)

# Print analytics
for price in item_prices:
    total += price
    if price > 60:
        costly_count += 1

print("\n==== ITEM PRICE ANALYTICS ====")
print("Total price: ₹" + str(total))
print("Costly items: " + str(costly_count))

# Print weekly offer slip
print("\n==== WEEKLY OFFERS ====")
for i in range(1, 7):
    print("Day " + str(i) + ": ₹" + str(offer_price) + " off")
    offer_price += 5

# Print vowels and space count
for ch in canteen_name:
    if ch in "aeiouAEIOU":
        vowel_count += 1
    elif ch == " ":
        space_count += 1

print("\n==== CANTEEN NAME ANALYSIS ====")
print("Vowels: " + str(vowel_count))
print("Spaces: " + str(space_count))

# Output
# ==== Fresh Food College Canteen ====
# 1. Veg Sandwich
# 2. Masala Dosa
# 3. Pav Bhaji
# 4. Chole Bhature
# 5. Veg Biryani
# 6. Idli Sambar
# 7. Paneer Roll
# 8. Aloo Paratha

# ==== ITEM PRICE ANALYTICS ====
# Total price: ₹475
# Costly items: 2

# ==== WEEKLY OFFERS ====
# Day 1: ₹10 off
# Day 2: ₹15 off
# Day 3: ₹20 off
# Day 4: ₹25 off
# Day 5: ₹30 off
# Day 6: ₹35 off

# ==== CANTEEN NAME ANALYSIS ====
# Vowels: 9
# Spaces: 3