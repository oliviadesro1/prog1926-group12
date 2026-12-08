import re
import time
import os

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
                last_record = lines[-1]
                current_id = int(last_record[3:9])

    # file isn't found. user is prompted to create a file or is returned to menu, otherwise they are returned to main menu
    except FileNotFoundError:
        print("No records file was found.")
       
        while True:
            create_record_file = input("Would you like to create a records file? (yes/no): ")
            match create_record_file.lower():

                # creating the file and initializing the first ID
                # displaying the new file name and path
                case "yes":
                    with open("records.txt", "x") as records:
                        print(f"Records file created as 'records.txt' at {os.path.abspath(records.name)}")
                        current_id = 100000
                        time.sleep(0.3)
                        break

                case "no":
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

        if emp_name.lower() == "q":
            print("Returning to menu...")
            time.sleep(0.3)
            return
        
        while not (re.fullmatch(valid_name_regex, emp_name)) or not len(emp_name) <= 20:
            print("Invalid name")
            emp_name = input("Enter employee name: ")

        # employee email
        emp_email = input("Enter employee email: ")

        if emp_email.lower() == "q":
            print("Returning to menu...")
            time.sleep(0.3)
            return

        while not (re.fullmatch(valid_email_regex, emp_email)) or not len(emp_email) <= 25:
            print("Invalid Email")
            emp_email = input("Enter employee email: ")

        #employee department
        emp_dep = input("Enter employee department: ")
        if emp_dep.lower() == "q":
            print("Returning to menu...")
            time.sleep(0.3)
            return

        while not (re.fullmatch(valid_dep_regex, emp_dep)) or not len(emp_dep) <= 10:
            print("Invalid department")
            emp_dep = input("Enter employee department: ")

        # user must confirm the employee details are correct before appending to the file
        print(f"\nName: {emp_name}\nEmail: {emp_email}\nDepartment: {emp_dep}")
        details_confirmation = input("Are these details correct? (yes/no): ")

        match details_confirmation.lower():

            # increments the ID by one and writes employee data to file
            case "yes":
                with open("records.txt", "a") as records:
                    current_id += 1
                    records.write(f"{"A  "}{current_id:6}{emp_name:20}{emp_email:25}{emp_dep:10}\n")
                    print(f"Employee record added to file under ID {current_id}.")
                    time.sleep(0.1)

                # asks user if they want to add another record, restarts the loop or returns to menu accordingly
                while True:
                    add_another = input("Would you like to add another record? (yes/no): ")

                    match add_another.lower():
                        case "yes":
                            break
                        case "no":
                            print("Returning to menu...")
                            time.sleep(0.3)
                            return
                        case _:
                            print("Invalid input.")  

            # employee data is not correct, returns user to menu
            case "no":
                print("Starting over...")
                time.sleep(0.3)
                continue

            case _:
                print("Invalid input.")

def search_by_id():
    pass

def temp_menu():
    while True:
        print("1 to add record, 2 to search record, 3 to quit")
        choice = input("enter: ")
        if choice == "1":
            add_record()
        elif choice == "2":
            search_by_id()
        elif choice == "3":
            print("goodbye")
            return
        else:
            print("invald")

temp_menu()