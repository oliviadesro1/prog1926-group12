import re
import os

def add_record():
    # opens records.text in read+ mode as records, closes automatically when complete
    with open("records.txt", "r+") as records:
        
        if os.path.getsize(record1) == 0:
            current_id = 100000
        else:
            record1 = records.read()
            records.seek(0,2)
            cursor = records.tell() - 67

            current_id = record1[cursor:cursor + 6]

    #User enters employee information
        print(current_id)
        current_id = int(current_id)
        current_id += 1
        
        #employee name
        while True:
            valid_name_regex = r"[a-zA-Z -]+"
            emp_name = input("Enter employee name: ")
            
            if not (re.fullmatch(valid_name_regex, emp_name)) or not len(emp_name) <= 20:
                print("Invalid name")

            break

        #employee email
        while True:
            valid_email_regex = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
            emp_email = input("Enter employee email: ")

            if not (re.fullmatch(valid_email_regex, emp_email)) or not len(emp_email) <= 25:
                print("Invalid Email")

            break

        #employee department
        while True:
            valid_dep_regex = r"[a-zA-Z -]+"
            emp_dep = input("Enter employee department: ")

            if not (re.fullmatch(valid_dep_regex, emp_dep)) or not len(emp_dep) <= 10:
                print("Invalid department")

            break

        records.write(f"{"A  "}  {current_id:6}  {emp_name:20}{emp_email:25}{emp_dep:10}\n")






def search_by_id():
    pass

def temp_menu():
    print("1 to add record, 2 to search record, 3 to quit")
    choice = input("enter: ")
    while True:
        if choice == "1":
            add_record()
            break
        elif choice == "2":
            search_by_id()
            break
        elif choice == "3":
            print("goodbye")
            break
        else:
            print("invald")
            break

temp_menu()


