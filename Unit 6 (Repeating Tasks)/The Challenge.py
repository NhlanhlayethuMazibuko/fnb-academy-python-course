# The Phone Directory Search

# Dictionary of contacts
contacts = {
    "Nhlanhla": "0821112222",
    "Lehlohonolo": "0713334444",
    "Lucky": "0835556666"
}

# Friend you want to search for
name = input("Which friend would you like to look for? ")

# Conditional check
if name in contacts:
    print(f"Found! {name}'s number is {contacts[name]}")
else:
    print("Contact not found.")