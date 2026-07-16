# User information collection
first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
bio_message = input("Enter a short bio: ")

# Create username combining first initial + last name in lowercase
username = f"{first_name[0]}{last_name}".lower()

# Display full name in title case
print(f"Full Name: {username.title()}")

# Strip trailing whitespace from the bio before displaying
print(f"Bio: {bio_message.strip()}")

# Count and display the number of characters in the bio
bio_length = len(bio_message)

# Replace any occurrence of ‘I am’ in the bio with ‘I’m’
bio_message = bio_message.replace("I am", "I'm")

# Display all output using f-strings
print(f"Username: {username}")
print(f"Bio: {bio_message}")
print(f"Character Count: {bio_length}")