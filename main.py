def show_menu():
    print("\n===== EMPLOYEE RECORDS SYSTEM =====")
    print("1. Add Record")
    print("2. View Records")
    print("3. Search Record by ID")
    print("4. Update Record")
    print("5. Delete Record")
    print("6. Exit")

    choice = input("Please enter your choice: ")
    return choice

def display_records():
    try:
        with open("employees.txt", "r") as file:
            records = file.readlines()

        if not records:
            print("No employee records found.")
            return

        print("\n===== EMPLOYEE RECORDS =====")

        for record in records:
            employee_id = record[0:6].strip()
            name = record[6:26].strip()
            email = record[26:51].strip()
            department = record[51:61].strip()

            print("----------------------------")
            print("Employee ID:", employee_id)
            print("Name:", name)
            print("Email:", email)
            print("Department:", department)

    except FileNotFoundError:
        print("Employee file not found.")
    

show_menu()
display_records()


