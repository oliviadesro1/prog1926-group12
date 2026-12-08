import re
import os


def show_menu():
    while True:
        print("\n=== MENU ===")
        print("1. Add Record")
        print("2. View Records")
        print("3. Search Record by ID")
        print("4. Update Record")
        print("5. Delete Record")
        print("6. Restore Record")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            pass

        elif choice == "2":
            pass

        elif choice == "3":
            pass

        elif choice == "4":
            update_record()

        elif choice == "5":
            delete_record()

        elif choice == "6":
            restore_record()

        elif choice == "7":
            print("Goodbye")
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
    # create file if it doesn't exist, and if the file is empty let the user know and leave
    # I do it this way to simultaneously check if there is no file, and if the file is empty
    with open("records.txt", "a+") as records:
        records.seek(0)
        if not records.read():
            print("Sorry no records exist")
            return

    wanted_record_id = input("What record ID would you like to update: ")
    # if the user's input is not a 6 digit number don't bother checking the records
    while True:
        if wanted_record_id.lower() == "q":
            print("Going back to menu")
            return
        # if the user entered a 6 digit number, leave the loop
        if re.fullmatch(r"[0-9]{6}", wanted_record_id):
            break
        wanted_record_id = input("Sorry that is not valid. Please enter a valid record ID or q to quit: ")

    with open("records.txt") as records:
        # default value for record index, updates when id is found
        wanted_record_index = -1
        lines = records.readlines()
        for x in range(len(lines)):
            # x represents the line in the record we are looking at, 1:7 slices the string to only the ID, lines[x][0] checks deletion status
            if lines[x][1:7] == wanted_record_id and lines[x][0] == "A":
                wanted_record_index = x
                break
    # catches records that don't exist
    if wanted_record_index == -1:
        print("Sorry that record does not exist")
        return

    # this code only runs if the user entered a valid ID
    print("At any point enter q to quit or s to skip and keep value the same")
    employee_name = input("Enter the employee's name: ")
    # I use a do while loop here because q and s are valid inputs for certain fields, so I use it to run the q and s checks before the regex check, and repeat them every time the user enters a new input
    while True:
        if employee_name.lower() == "q":
            print("Going back to menu")
            return
        if employee_name.lower() == "s":
            print("Keeping value identical and moving on")
            break
        # if the user entered a name less then or equal to 20 characters using only letters, spaces, and hyphens, leave the loop
        if re.fullmatch(r"[a-zA-Z -]+", employee_name) and len(employee_name) <= 20:
            break
        employee_name = input("Sorry that is not valid. Please enter a valid name, q to quit, or s to skip: ")

    employee_email = input("Enter the employee's email: ")
    while True:
        if employee_email.lower() == "q":
            print("Going back to menu")
            return
        if employee_email.lower() == "s":
            print("Keeping value identical and moving on")
            break
        # if the user entered a valid email less then or equal to 25 characters, leave the loop
        if re.fullmatch(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", employee_email) and len(employee_email) <= 25:
            break
        employee_email = input("Sorry that is not valid. Please enter a valid email, q to quit, or s to skip: ")

    employee_department = input("Enter your department: ")
    while True:
        if employee_department.lower() == "q":
            print("Going back to menu")
            return
        if employee_department.lower() == "s":
            print("Keeping value identical and moving on")
            break
        # if the user entered a department less then or equal to 10 characters using only letters, spaces, and hyphens, leave the loop
        if re.fullmatch(r"[a-zA-Z -]+", employee_department) and len(employee_department) <= 10:
            break
        employee_department = input("Sorry that is not valid. Please enter a valid department, q to quit, or s to skip: ")

    # since windows adds a /r to lines, the length of one record on windows is 64, and on unix it is 63
    RECORD_SIZE = 64 if os.name == "nt" else 63
    # amount of characters for each item:
    # deletion status:1  ID: 6  name: 20  email 25  department 10
    with open("records.txt", "r+b") as records:  # I use binary mode so I can do relative seeks
        records.seek((wanted_record_index * RECORD_SIZE) + 1)  # +1 to skip record status
        # we have to use .encode after the string because we are in binary mode
        records.write(f"{wanted_record_id:6}".encode())
        # if the user skipped the value, jump ahead and don't write anything, override current value if they entered an actual value
        records.seek(20, 1) if employee_name.lower() == "s" else records.write(f"{employee_name:20}".encode())
        records.seek(25, 1) if employee_email.lower() == "s" else records.write(f"{employee_email:25}".encode())
        records.seek(10, 1) if employee_department.lower() == "s" else records.write(f"{employee_department:10}".encode())

    print("Record updated!")


def delete_record():
    # create file if it doesn't exist, and if the file is empty let the user know and leave
    # I do it this way to simultaneously check if there is no file, and if the file is empty
    with open("records.txt", "a+") as records:
        records.seek(0)
        if not records.read():
            print("Sorry no records exist")
            return

    wanted_record_id = input("What record ID would you like to delete: ")
    # If the user's input is not a 6 digit number don't bother checking the records
    while True:
        if wanted_record_id.lower() == "q":
            print("Going back to menu")
            return
        # if the user entered a 6 digit number, leave the loop
        if re.fullmatch(r"[0-9]{6}", wanted_record_id):
            break
        wanted_record_id = input("Sorry that is not valid. Please enter a valid record ID or q to quit: ")

    with open("records.txt") as records:
        wanted_record_index = -1
        lines = records.readlines()
        for x in range(len(lines)):
            # x represents the line in the record we are looking at, 1:7 slices the string to only the ID, lines[x][0] checks deletion status
            if lines[x][1:7] == wanted_record_id and lines[x][0] == "A":
                wanted_record_index = x
                break
    if wanted_record_index == -1:
        print("Sorry that record does not exist")
        return

    # since windows adds a /r to lines, the length of one record on windows is 64, and on unix it is 63
    RECORD_SIZE = 64 if os.name == "nt" else 63
    with open("records.txt", "r+") as records:
        records.seek(wanted_record_index * RECORD_SIZE)
        records.write("D")  # we have to convert the string to bytes for binary mode, so we use b before the string

    print("Record deleted!")


def restore_record():
    # create file if it doesn't exist, and if the file is empty let the user know and leave
    # I do it this way to simultaneously check if there is no file, and if the file is empty
    with open("records.txt", "a+") as records:
        records.seek(0)
        if not records.read():
            print("Sorry no records exist")
            return

    wanted_record_id = input("What record ID would you like to restore: ")
    # If the user's input is not a 6 digit number don't bother checking the records
    while True:
        if wanted_record_id.lower() == "q":
            print("Going back to menu")
            return
        # if the user entered a 6 digit number, leave the loop
        if re.fullmatch(r"[0-9]{6}", wanted_record_id):
            break
        # this only runs if the user entered a value other then a 6 digit number or the letter q
        wanted_record_id = input("Sorry that is not valid. Please enter a valid record ID or q to quit: ")

    with open("records.txt") as records:
        wanted_record_index = -1
        lines = records.readlines()
        for x in range(len(lines)):
            # x represents the line in the record we are looking at, 1:7 slices the string to only the ID
            if lines[x][1:7] == wanted_record_id and lines[x][0] == "D":
                wanted_record_index = x
                break
    if wanted_record_index == -1:
        print("Sorry that record does not exist")
        return

    # since windows adds a /r to lines, the length of one record on windows is 64, and on unix it is 63
    RECORD_SIZE = 64 if os.name == "nt" else 63
    with open("records.txt", "r+") as records:
        records.seek(wanted_record_index * RECORD_SIZE)
        records.write("A")

    print("Record restored!")


show_menu()
