from contacts import (
    contacts,
    show_contact_list,
    add_new_user,
    remove_user,
    search_contact
)


def show_menu():
    print()
    print("Welcome to Contactlist :)")
    print("1. Show Contact")
    print("2. Search Contact")
    print("3. Add Contact")
    print("4. Remove Contact")
    print("5. Exit")
    print()


while True:
    show_menu()
    choice = input("Choose : ").lower()

    if choice == "1" or choice == "show contact":
        show_contact_list(contacts)

    elif choice == "2" or choice == "search contact":
        search_contact(contacts)

    elif choice == "3" or choice == "add contact":
        add_new_user(contacts)

    elif choice == "4" or choice == "remove contact":
        remove_user(contacts)

    elif choice == "5" or choice == "exit":
        break

    else:
        print("Invalid input!")
        print("Try again")