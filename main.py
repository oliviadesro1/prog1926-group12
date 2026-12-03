import re


def show_menu():
    while True:
        print("\n=== MENU ===")
        print("1. Add Record")
        print("2. View Records")
        print("3. Search Record by ID")
        print("4. Update Record")
        print("5. Delete Record")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_record()

        elif choice == "2":
            pass

        elif choice == "3":
            pass

        elif choice == "4":
            update_record()

        elif choice == "5":
            delete_record()

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")


def add_record():
    pass


def display_records():
    pass


def search_by_id():
    pass


def update_record():
    wanted_record_id = input("What record ID would you like to access: ")
    # If the user's input is not a 6 digit number don't bother checking the records
    while not re.fullmatch(r"[0-9]{6}", wanted_record_id):
        wanted_record_id = input("Sorry that is not valid. Please enter a valid record ID or q to quit: ")
        if wanted_record_id.lower() == "q":
            print("Going back to menu")
            return

    with open("records.txt") as records:
        wanted_record_index = -1
        lines = records.readlines()
        for x in range(len(lines)):
            if lines[x][3:9] == wanted_record_id:
                wanted_record_index = x
                break
    if wanted_record_index == -1:
        print("Sorry that record does not exist")
        return

    # this code only runs if the user entered a valid ID
    employee_name = input("Enter the employee's name: ")
    while (not re.fullmatch(r"[a-zA-Z -]+", employee_name)) or len(employee_name) > 20:
        employee_name = input("Sorry that is not valid. Please enter a valid name or q to quit: ")
        if employee_name.lower() == "q":
            print("Going back to menu")
            return

    employee_email = input("Enter the employee's email: ")
    while (not re.fullmatch(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", employee_email)) or len(employee_email) > 25:
        print("Sorry that is not valid. Please enter a valid email: ")
        return

    employee_department = input("Enter your department: ")
    while (not re.fullmatch(r"[a-zA-Z]+", employee_department)) or len(employee_department) > 10:
        print("Sorry that is not valid. Please enter a valid name: ")
        return

    # amount of characters for each item:
    # deletion status:1 (2 extra spaces)  ID: 6 (2 extra spaces)  name: 20  email 25  program 10
    updated_record = f"{"A  "}{wanted_record_id:8}{employee_name:20}{employee_email:25}{employee_department:10}\n"

    with open("records.txt", "r+") as records:
        records.seek(wanted_record_index * 67)
        records.write(updated_record)


def delete_record():
    wanted_record_id = input("What record ID would you like to access: ")
    # If the user's input is not a 6 digit number don't bother checking the records
    if not re.fullmatch(r"[0-9]{6}", wanted_record_id):
        print("Sorry that is not a valid record ID")
        return

    with open("records.txt") as records:
        wanted_record_index = -1
        lines = records.readlines()
        for x in range(len(lines)):
            if lines[x][3:9] == wanted_record_id:
                wanted_record_index = x
                break
    if wanted_record_index == -1:
        print("Sorry that record does not exist")
        return

    with open("records.txt", "r+") as records:
        records.seek(wanted_record_index * 67)
        records.write("D")


show_menu()
