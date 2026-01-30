from services.contact_service import (
    add_contact,
    find_contact_by_name,
    find_contact_by_phone,
    find_contact,
    update_contact,
    delete_contact,
    search_contacts,
)


def print_loop_prints():
    print("1) Add contact")
    print("2) Find contact by name")
    print("3) Find contact by phone")
    print("4) Find all contacts")
    print("5) Update contact")
    print("6) Delete contact")
    print("7) Exit")


def main():
    # for this commit i added a comment
    print("Contacts MongoDB")
    print_loop_prints()

    while True:
        choice = input("Choice: ")

        match choice:
            case "1":
                name = input("Name: ")
                phone = input("Phone: ")
                note = input("Note: ")
                id = add_contact(name, phone, note)
                print("Contact added with ID:", id)
                print_loop_prints()
            case "2":
                name = input("Name to search: ")
                result = find_contact_by_name(name)
                for r in result:
                    print(r)
                print_loop_prints()
            case "3":
                phone = input("Phone to search: ")
                result = find_contact_by_phone(phone)
                for r in result:
                    print(r)
                print_loop_prints()
            case "4":
                contacts = find_contact()
                for contact in contacts:
                    print(
                        "Name:",
                        contact["name"],
                        "\nPhone:",
                        contact["phone"],
                        "\nNote:",
                        contact["note"],
                    )
                print_loop_prints()
            case "5":
                contacts = search_contacts("update")
                if not contacts:
                    print_loop_prints()
                    continue

                contact_id = contacts[0]["_id"]
                name = input("New Name (leave blank to keep current): ")
                phone = input("New Phone (leave blank to keep current): ")
                note = input("New Note (leave blank to keep current): ")

                name = name if name else None
                phone = phone if phone else None
                note = note if note else None

                success = update_contact(contact_id, name, phone, note)
                if success:
                    print("Contact updated successfully.")
                else:
                    print("No changes made or contact not found.")
                print_loop_prints()
            case "6":
                contacts = search_contacts("delete")
                if not contacts:
                    print_loop_prints()
                    continue
                contact_id = contacts[0]["_id"]
                success = delete_contact(contact_id)
                if success:
                    print("Contact deleted successfully.")
                else:
                    print("Contact not found.")
                print_loop_prints()
            case "7":
                print("Exiting...")
                break
            case "8":
                print("Invalid choice. Please try again.")
                print_loop_prints()


if __name__ == "__main__":
    main()
