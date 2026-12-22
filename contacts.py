import uuid


contacts = {
    str(uuid.uuid4()): {
        "name": "nrg",
        "phone_number": "1234567891"
    }
}


def show_contact_list(contacts):
    names = []

    for user_id in contacts:
        names.append(contacts[user_id]["name"])

    names.sort()

    for name in names:
        print(name)


def add_new_user(contacts):
    name = input("Enter Name : ")
    phone_number = input("Enter Number Phone : ")

    user_id = str(uuid.uuid4())

    contacts[user_id] = {
        "name": name,
        "phone_number": phone_number
    }

    print(f"{name} added")


def remove_user(contacts):
    contact_name = input("Enter Contact name: ")
    found = False

    for user_id in list(contacts):
        if contact_name.lower() == contacts[user_id]["name"].lower():
            contacts.pop(user_id)
            print(f"{contact_name} removed!")
            found = True
            break

    if not found:
        print("user is not defined!")


def search_contact(contacts):
    found = False
    search_name = input("Enter Contact name : ")

    for user_id in contacts:
        if search_name.lower() in contacts[user_id]["name"].lower():
            found = True

            print(f"Name : {contacts[user_id]['name']}")
            print(f"Phone : {contacts[user_id]['phone_number']}")

    if not found:
        print(f"Name : {search_name} not found!")