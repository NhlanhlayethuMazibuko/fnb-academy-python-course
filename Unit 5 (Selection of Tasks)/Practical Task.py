# Build a command-line contact book

# Contact list
contacts = []

# Main menu
while True:

    print("\n===== CONTACT MANAGER =====")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Delete Contact")
    print("4. View All Contacts")
    print("5. Exit")

    choice = input("Choose an option: ")

    # Add Contact
    if choice == "1":

        name = input("Enter name: ")
        phone = input("Enter phone number: ")
        email = input("Enter email: ")

        contact = {
            "name": name,
            "phone": phone,
            "email": email
        }

        contacts.append(contact)

        print("Contact added successfully!")

    # Search Contact
    elif choice == "2":

        name = input("Enter the name to search: ")

        found = False

        for contact in contacts:

            if contact["name"].lower() == name.lower():

                print("--- CONTACT FOUND ---")
                print(f"Name : {contact['name']}")
                print(f"Phone: {contact['phone']}")
                print(f"Email: {contact['email']}")

                found = True
                break

        if found == False:
            print("Contact not found.")

    # Delete Contact
    elif choice == "3":

        name = input("Enter the name to delete: ")

        found = False

        for contact in contacts:

            if contact["name"].lower() == name.lower():

                contacts.remove(contact)

                print("Contact deleted successfully!")

                found = True
                break

        if found == False:
            print("Contact not found.")

    # View All Contacts
    elif choice == "4":

        if len(contacts) == 0:

            print("No contacts available.")

        else:

            print("\n===== CONTACT LIST =====")

            for contact in contacts:

                print("----------------------------")
                print(f"Name : {contact['name']}")
                print(f"Phone: {contact['phone']}")
                print(f"Email: {contact['email']}")

            print("----------------------------")

    elif choice == "5":

        print("Thank you for using Contact Manager!")
        break

    else:

        print("Invalid choice. Please try again.")