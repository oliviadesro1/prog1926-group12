import re
import time

def add_record():

    # opens records.text in read+ mode as records, closes automatically when complete
    with open("records.txt", "r") as records:

        lines = records.readlines()

        if len(lines) == 0:
            current_id = 100000
        else:
            last_record = lines[-1]
            current_id = int(last_record[3:9])

        
    # regex rules
    valid_name_regex = r"[a-zA-Z -]+"
    valid_email_regex = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
    valid_dep_regex = r"[a-zA-Z -]+"

    # loop for entering employee information
    while True:
        user_confirmation = None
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


        emp_dep = input("Enter employee department: ")
        if emp_dep.lower() == "q":
            print("Returning to menu...")
            time.sleep(0.3)
            return

        while not (re.fullmatch(valid_dep_regex, emp_dep)) or not len(emp_dep) <= 10:
            print("Invalid department")
            emp_dep = input("Enter employee department: ")

        print(f"\nName: {emp_name}\nEmail: {emp_email}\nDepartment: {emp_dep}")
        user_confirmation = input("Are these details correct? (yes/no): ")

        match user_confirmation.lower():
            case "yes":
                with open("records.txt", "a") as records:
                    current_id += 1
                    records.write(f"{"A  "}{current_id:6}  {emp_name:20}{emp_email:25}{emp_dep:10}\n")
                    print(f"Employee record added to file under ID {current_id}.")
                    break
            
            case "no":
                print("Starting over...")
                time.sleep(0.3)
                continue

    return

def search_by_id():
    pass

def temp_menu():
    print("1 to add record, 2 to search record, 3 to quit")

    while True:
        choice = input("enter: ")
        if choice == "1":
            add_record()
        elif choice == "2":
            search_by_id()
        elif choice == "3":
            print("goodbye")
            break
        else:
            print("invald")

temp_menu()


