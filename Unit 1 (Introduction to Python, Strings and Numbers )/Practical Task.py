#Collect user information
first_name = input("Enter your first name: ")
surname = input("Enter your surname: ")
age = input("Enter your age: ")
favourite_number = float(input("Enter your favourite number: "))

# Display user information
print(f"Welcome. {first_name} {surname}!")

# Display name in different formats
full_name = f"{first_name} {surname}"

# Display name in uppercase
print(f"{full_name.upper()}")
print(f"{full_name.title()}")

#Calculate and display age in months
age_in_months = int(age) * 12
print(f"Your age in months is: {age_in_months}")

# Round fave number to 2 decimal points
rounded_favourite_number = round(favourite_number, 2)
print(f"Your favourite number rounded to 2 decimal points is : {rounded_favourite_number}")

# Printing data types
print("First name:" , type(first_name))
print("Surname:" , type(surname))
print("Age:" , type(age))
print("Favourite number:" , type(favourite_number))