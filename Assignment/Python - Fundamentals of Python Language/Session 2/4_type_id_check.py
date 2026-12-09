# Create variables of different data type
fee = 6000
rate = 4.2
gym_name = "BeFIT"
is_open = True
workouts = ["Yoga", "Cardio", "Weights"]
trainer = {"name": "Amit Shah", "Age": 27}

# Print variable data types
print(f"Fee type: {type(fee)}")
print(f"Rate type: {type(rate)}")
print(f"Gym name type: {type(gym_name)}")
print(f"Open flag type: {type(is_open)}")
print(f"Workouts type: {type(workouts)}")
print(f"Trainer type: {type(trainer)}")

# Copy variable value
fee_copy = fee
print("\nIDs before update:")
print(f"Fee ID: {id(fee)}")
print(f"Fee Copy ID: {id(fee_copy)}")

# Update the copied value
fee_copy = 6500
print("\nIDs after update:")
print(f"Fee ID: {id(fee)}")
print(f"Fee Copy ID: {id(fee_copy)}")
