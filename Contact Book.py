
import json
import os

FILE_NAME = "contacts.json"


def load_contacts():
    """Load contacts from JSON file."""
    try:
        with open(FILE_NAME, "r") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_contacts(contacts):
    """Save contacts to JSON file."""
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)


def add_contact(contacts):
    name = input("Enter name: ").strip()
    phone = input("Enter phone: ").strip()
    email = input("Enter email: ").strip()

    if not name or not phone:
        print("Name and phone are required.")
        return

    contacts.append({
        "name": name,
        "phone": phone,
        "email": email
    })
    save_contacts(contacts)
    print("Contact added successfully!")


def list_contacts(contacts):
    if not contacts:
        print("No contacts found.")
        return

    for index, contact in enumerate(contacts, 1):
        print(f"\n{index}. Name: {contact['name']}")
        print(f"   Phone: {contact['phone']}")
        print(f"   Email: {contact['email']}")


def search_contact(contacts):
    search = input("Enter name to search: ").strip().lower()

    results = [
        contact for contact in contacts
        if search in contact["name"].lower()
    ]

    if results:
        for contact in results:
            print(contact)
    else:
        print("No matching contacts found.")


def edit_contact(contacts):
    search = input("Enter the name to edit: ").strip().lower()

    matches = [
        contact for contact in contacts
        if search in contact["name"].lower()
    ]

    if not matches:
        print("Contact not found.")
        return

    if len(matches) > 1:
        print("Multiple matches found:")
        for index, contact in enumerate(matches, 1):
            print(f"{index}. {contact['name']}")
        print("Please search using a more specific name.")
        return

    contact = matches[0]

    print("Press Enter to keep the existing value.")
    name = input(f"Name [{contact['name']}]: ").strip()
    phone = input(f"Phone [{contact['phone']}]: ").strip()
    email = input(f"Email [{contact['email']}]: ").strip()

    if name:
        contact["name"] = name
    if phone:
        contact["phone"] = phone
    if email:
        contact["email"] = email

    save_contacts(contacts)
    print("Contact updated successfully!")


def delete_contact(contacts):
    search = input("Enter the name to delete: ").strip().lower()

    matches = [
        contact for contact in contacts
        if search in contact["name"].lower()
    ]

    if not matches:
        print("Contact not found.")
        return

    if len(matches) > 1:
        print("Multiple matches found. Use a more specific name.")
        return

    contact = matches[0]
    contacts.remove(contact)
    save_contacts(contacts)
    print("Contact deleted successfully!")


def main():
    contacts = load_contacts()

    while True:
        print("\n===== CONTACT BOOK =====")
        print("1. Add Contact")
        print("2. List Contacts")
        print("3. Search Contact")
        print("4. Edit Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            list_contacts(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            edit_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
