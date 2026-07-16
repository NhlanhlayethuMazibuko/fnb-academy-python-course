# Fuel Cost Calculator

# How many kms the user wants to drive
distance = float(input("Number of kilometers you want to drive: "))

# Current petrol price per liter
petrol_price = float(input("Current price per liter (R): "))

# Calculate liters needed
liters_needed = distance / 10

# Calculate total cost
total_cost = liters_needed * petrol_price

# Round off total cost to 2 decimals
final_cost = round(total_cost, 2)

# Display results
print(f"Distance to drive: {distance} km")
print(f"Petrol price: R{petrol_price} ")
print(f"Fuel needed: {liters_needed} liters")
print(f"Total cost: R{final_cost}")