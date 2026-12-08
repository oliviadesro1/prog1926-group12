import re
import time
import os


def show_menu():
    try:
        while True:
            print("\n===== EMPLOYEE RECORDS SYSTEM =====")
            print("1. Add Record")
            print("2. View Records")
            print("3. Search Record by ID")
            print("4. Update Record")
            print("5. Delete Record")
            print("6. Restore Record")
            print("7. Exit")

            choice = input("Please enter your choice: ")

            if choice == "1":
                add_record()
            elif choice == "2":
                display_records()
            elif choice == "3":
                search_by_id()
            elif choice == "4":
                update_record()
            elif choice == "5":
                delete_record()
            elif choice == "6":
                restore_record()
            elif choice == "7":
                print("Goodbye!")
                break
            else:
                print("Invalid input")
    except KeyboardInterrupt:
        print("Goodbye")
    except Exception as e:
        print("Something went wrong:", e)


def add_record():

    # finding the most recent employee ID to generate the next
    # tries to find the file first
    try:
        with open("records.txt", "r") as records:

            lines = records.readlines()

            # prepares for first ID to be 100001 or finds most recent ID
            if len(lines) == 0:
                current_id = 100000
            else:
                # jumps to last index in the list
                last_record = lines[-1]
                current_id = int(last_record[1:7])

    # file isn't found. user is prompted to create a file or is returned to menu, otherwise they are returned to main menu
    except FileNotFoundError:
        print("No records file was found.")

        while True:
            create_record_file = input("Would you like to create a records file? (yes/no): ")
            match create_record_file.lower():

                # creating the file and initializing the first ID
                # displaying the new file name and path
                case "yes" | "y":
                    with open("records.txt", "x") as records:
                        print(f"Records file created as 'records.txt' at {os.path.abspath(records.name)}")
                        current_id = 100000
                        time.sleep(0.3)
                        break

                case "no" | "n":
                    print("Returning to menu...")
                    time.sleep(0.3)
                    return

                case _:
                    print("Invalid input")

    # regex rules
    valid_name_regex = r"[a-zA-Z -]+"
    valid_email_regex = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
    valid_dep_regex = r"[a-zA-Z -]+"

    # loop for entering employee information. checks for "q" to quit + regex validation on each input
    while True:
        details_confirmation = None
        print("Enter Q at any time to cancel and exit.")

        # employee name
        emp_name = input("Enter employee name: ")

        # checks for regex and q
        if emp_name.lower() == "q":
            print("Returning to menu...")
            time.sleep(0.3)
            return

        while not (re.fullmatch(valid_name_regex, emp_name)) or not len(emp_name) <= 20:
            print("Invalid name")
            emp_name = input("Enter employee name: ")

        # employee email
        emp_email = input("Enter employee email: ")

        # checks for regex and q
        if emp_email.lower() == "q":
            print("Returning to menu...")
            time.sleep(0.3)
            return

        while not (re.fullmatch(valid_email_regex, emp_email)) or not len(emp_email) <= 25:
            print("Invalid Email")
            emp_email = input("Enter employee email: ")

        # employee department
        emp_dep = input("Enter employee department: ")

        # checks for regex and q
        if emp_dep.lower() == "q":
            print("Returning to menu...")
            time.sleep(0.3)
            return

        while not (re.fullmatch(valid_dep_regex, emp_dep)) or not len(emp_dep) <= 10:
            print("Invalid department")
            emp_dep = input("Enter employee department: ")

        # user must confirm the employee details are correct before appending to the file
        print(f"\nName: {emp_name}\nEmail: {emp_email}\nDepartment: {emp_dep}")
            
        while True:
            details_confirmation = input("Are these details correct? (yes/no): ")
            match details_confirmation.lower():

                # increments the ID by one and writes employee data to file
                case "yes" | "y":
                    with open("records.txt", "a") as records:
                        current_id += 1
                        records.write(f"{"A"}{current_id:6}{emp_name:20}{emp_email:25}{emp_dep:10}\n")
                        print(f"Employee record added to file under ID {current_id}.")
                        time.sleep(0.1)

                    # asks user if they want to add another record, restarts the loop or returns to menu accordingly
                    while True:
                        add_another = input("Would you like to add another record? (yes/no): ")

                        match add_another.lower():
                            case "yes" | "y":
                                break
                            case "no" | "n":
                                print("Returning to menu...")
                                time.sleep(0.3)
                                return
                            case _:
                                print("Invalid input.")

                # employee data is not correct, returns user to menu
                case "no" | "n":
                    print("Starting over...")
                    time.sleep(0.3)
                    continue

                case _:
                    print("Invalid input.")


def display_records():
    try:
        with open("records.txt", "r") as file:
            records = file.readlines()

        if not records:
            print("No employee records found.")
            return

        print("\n===== EMPLOYEE RECORDS =====")

        for record in records:
            if record[0] == "A":

                employee_id = record[1:7].strip()
                name = record[7:27].strip()
                email = record[27:52].strip()
                department = record[52:62].strip()

                print("----------------------------")
                print("Employee ID:", employee_id)
                print("Name:", name)
                print("Email:", email)
                print("Department:", department)
                confirm = input("Press return to continue or Q to quit")
                if confirm.lower() == "q":
                    print("Returning to menu...")
                    break
                else:
                    continue
            elif record[0] == "D":
                continue

    except FileNotFoundError:
        print("Employee file not found.")


def search_by_id():

    # checking if the file exists and has content
    try:
        with open("records.txt", "r") as records:

            lines = records.readlines()

            # this runs when the file is empty
            if len(lines) == 0:
                print("There are no employee records in your file. Please add a record to search by ID.")
                time.sleep(0.3)
                return

    # file isn't found. user is prompted to create a file or is returned to menu, otherwise they are returned to main menu
    except FileNotFoundError:
        print("No records file was found.")

        while True:
            create_record_file = input("Would you like to create a records file? (yes/no): ")
            match create_record_file.lower():

                # creating the file and displaying the new file name and path
                case "yes" | "y":
                    with open("records.txt", "x") as records:
                        print(f"Records file created as 'records.txt' at {os.path.abspath(records.name)}")
                        print("Add an employee record to search by ID.")
                        time.sleep(0.3)
                        return

                case "no" | "n":
                    print("Returning to menu...")
                    time.sleep(0.3)
                    return

                case _:
                    print("Invalid input")

    # regex rules
    valid_id_regex = r"[0-9]{6}|q"

    # loop for entering the employee ID
    while True:
        search_id = input("\nEnter the six digit employee ID to search by or enter Q to return to menu: ")

        # checks for regex and q
        while not re.fullmatch(valid_id_regex, search_id.lower()):
            print("Invalid ID.")
            search_id = input("\nEnter the six digit employee ID to search by or enter Q to return to menu: ")

        if search_id.lower() == "q":
            print("Returning to menu...")
            time.sleep(0.3)
            return

        with open("records.txt", "r") as records:
            # initializing correct line index. will be updated if ID is found
            search_id_index = -1

            lines = records.readlines()

            # loop that looks for the matching ID and deletion status
            # updates search line index if found
            for line in range(len(lines)):
                if lines[line][1:7] == search_id and lines[line][0] == 'A':
                    search_id_index = line
                    break

        with open("records.txt", "r+") as records:

            # if ID wasn't found
            if search_id_index == -1:
                print(f"No active record found under ID '{search_id}'.")

            # if ID was found
            else:
                if os.name == "nt":
                    RECORD_SIZE = 64
                else:
                    RECORD_SIZE = 63

                # seeking to the correct line based on the previously found index
                records.seek(search_id_index * RECORD_SIZE)

                # storing the line as a string in 'record'
                record = records.readline()

                # slicing the string and striping whitespace
                emp_id = record[1:7].strip()
                emp_name = record[7:27].strip()
                emp_email = record[27:52].strip()
                emp_dep = record[52:62].strip()

                print("\n===== EMPLOYEE RECORD =====")
                print("---------------------------")
                print(f"Employee ID: {emp_id}\nName: {emp_name}\nEmail: {emp_email}\nDepartment: {emp_dep}\n")

                # asks user if they want to search again. repeats or breaks search loop appropriately
                while True:
                    time.sleep(0.1)
                    search_again = input("Would you like to look up another record? (yes/no): ")

                    match search_again.lower():
                        case "yes" | "y":
                            break
                        case "no" | "n":
                            print("Returning to menu...")
                            time.sleep(0.3)
                            return
                        case _:
                            print("Invalid input.")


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

    print("Record updated!")

    # user must confirm the employee details are correct before appending to the file
    print(f"\nName: {employee_name if employee_name.lower() != "s" else "Skipped"}\nEmail: {employee_email if employee_email.lower() != "s" else "Skipped"}\nDepartment: {employee_department if employee_department.lower() != "s" else "Skipped"}")
    while True:
        details_confirmation = input("Are these details correct? (yes/no): ")
        match details_confirmation.lower():
            # updates the corresponding record
            case "yes" | "y":
                # if it's a windows machine, add an extra character to account for /r
                if os.name == "nt":
                    RECORD_SIZE = 64
                else:
                    RECORD_SIZE = 63
                # amount of characters for each item:
                # deletion status:1  ID: 6  name: 20  email 25  department 10
                with open("records.txt", "r+") as records:
                    offset = wanted_record_index * RECORD_SIZE
                    records.seek(offset + 1)  # +1 to skip record status
                    records.write(f"{wanted_record_id:6}")
                    # if the user skipped the value, jump ahead and don't write anything, override current value if they entered an actual value
                    records.seek(offset + 27) if employee_name.lower() == "s" else records.write(f"{employee_name:20}")
                    records.seek(offset + 52) if employee_email.lower() == "s" else records.write(f"{employee_email:25}")
                    records.seek(offset + 62) if employee_department.lower() == "s" else records.write(f"{employee_department:10}")
                    # asks user if they want to add another record, restarts the loop or returns to menu accordingly
                while True:
                    add_another = input("Would you like to add another record? (yes/no): ")
                    match add_another.lower():
                        case "yes" | "y":
                            try:
                                update_record()
                                return
                            except RecursionError:
                                update_record("Sorry too many values have been updated, returning to menu")
                            break
                        case "no" | "n":
                            print("Returning to menu...")
                            time.sleep(0.3)
                            return
                        case _:
                            print("Invalid input.")
            # employee data is not correct, returns user to menu
            case "no" | "n":
                print("Starting over...")
                time.sleep(0.3)
                try:
                    update_record()
                    return
                except RecursionError:
                    print("Sorry too many values have been added. Going back to menu")
                    time.sleep(0.3)
            case _:
                print("Invalid input")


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

    # if it's a windows machine, add an extra character to account for /r
    if os.name == "nt":
        RECORD_SIZE = 64
    else:
        RECORD_SIZE = 63
    with open("records.txt", "r+") as records:
        records.seek(wanted_record_index * RECORD_SIZE)
        records.write("D")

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

    # if it's a windows machine, add an extra character to account for /r
    if os.name == "nt":
        RECORD_SIZE = 64
    else:
        RECORD_SIZE = 63
    with open("records.txt", "r+") as records:
        records.seek(wanted_record_index * RECORD_SIZE)
        records.write("A")

    print("Record restored!")


show_menu()
