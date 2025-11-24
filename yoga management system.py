# Simple Yoga Management System

yoga_members = []

def add_member():
    print("\n--- Add New Member ---")
    name = input("Enter member name: ")
    age = input("Enter age: ")
    yoga_type = input("Enter yoga type (e.g., Hatha, Ashtanga, Power Yoga): ")

    member = {
        "name": name,
        "age": age,
        "yoga_type": yoga_type
    }
    yoga_members.append(member)
    print("Member added successfully!\n")


def view_members():
    print("\n--- Member List ---")
    if not yoga_members:
        print("No members registered yet.\n")
        return
    
    for i, member in enumerate(yoga_members, start=1):
        print(f"{i}. Name: {member['name']}, Age: {member['age']}, Yoga Type: {member['yoga_type']}")
    print()


def search_member():
    print("\n--- Search Member ---")
    name = input("Enter name to search: ")
    found = False
    
    for member in yoga_members:
        if member['name'].lower() == name.lower():
            print(f"Found: Name: {member['name']}, Age: {member['age']}, Yoga Type: {member['yoga_type']}\n")
            found = True
            break
    
    if not found:
        print("Member not found.\n")


def delete_member():
    print("\n--- Delete Member ---")
    name = input("Enter name to delete: ")
    global yoga_members

    yoga_members = [m for m in yoga_members if m['name'].lower() != name.lower()]
    print("Member deleted (if existed).\n")


def main_menu():
    while True:
        print("==== Yoga Management System ====")
        print("1. Add Member")
        print("2. View Members")
        print("3. Search Member")
        print("4. Delete Member")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_member()
        elif choice == "2":
            view_members()
        elif choice == "3":
            search_member()
        elif choice == "4":
            delete_member()
        elif choice == "5":
            print("Exiting... Thank you!")
            break
        else:
            print("Invalid choice. Please try again.\n")


# Run the system
main_menu()