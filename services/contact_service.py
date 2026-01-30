from db import get_db  # oppure import db e poi usare db.get_db()

from bson import ObjectId  # serve per convertire una stringa in ObjectId per le query

db = get_db()
contacts = db["contacts"]


def add_contact(name, phone, note=""):
    document = {"name": name, "phone": phone, "note": note}
    return contacts.insert_one(document).inserted_id


def find_contact():
    return list(contacts.find())


def find_contact_by_name(name):
    return list(contacts.find({"name": name}))


def find_contact_by_phone(phone):
    return list(contacts.find({"phone": phone}))


def update_contact(contact_id, name=None, phone=None, note=None):
    update_data = {}

    if name is not None:
        update_data["name"] = name
    if phone is not None:
        update_data["phone"] = phone
    if note is not None:
        update_data["note"] = note

    if not update_data:  # if not update_data is empty
        return False  # nothing to update

    result = contacts.update_one({"_id": ObjectId(contact_id)}, {"$set": update_data})

    return result.modified_count > 0


def delete_contact(contact_id):
    result = contacts.delete_one({"_id": ObjectId(contact_id)})
    return result.deleted_count > 0


def search_contacts(keyword):
    search_choice = input(
        f"To {keyword} a contact, provide one of the following details: Name/Phone.\n"
    )
    if search_choice.lower() == "name":
        name = input("Enter the name of the contact to update: ")
        contacts = find_contact_by_name(name)
    elif search_choice.lower() == "phone":
        phone = input("Enter the phone of the contact to update: ")
        contacts = find_contact_by_phone(phone)
    else:
        print("Invalid search choice.")
        return []
    if not contacts:
        print("No contact found.")
        return []
    return contacts
