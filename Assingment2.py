
import csv
import os

DATA_FILE = "employees.csv"


# Function to insert a new employee
def insert_employee():

    emp_data = [
        input("Employee ID: "),
        input("Employee Name: "),
        input("Department Name: "),
        input("Monthly Salary: ")
    ]

    with open(DATA_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(emp_data)

    print("New employee added successfully!")


# Function to show all employee records
def view_employees():

    if not os.path.isfile(DATA_FILE):
        print("No records found!")
        return

    with open(DATA_FILE, "r", newline="") as f:
        employee_list = list(csv.reader(f))

    if len(employee_list) == 0:
        print("Employee database is empty.")
        return

    print("\n===== EMPLOYEE DETAILS =====")

    for emp in employee_list:
        print("Employee ID:", emp[0])
        print("Employee Name:", emp[1])
        print("Department:", emp[2])
        print("Salary:", emp[3])
        print("-----------------------------")


# Function to modify employee information
def modify_employee():

    emp_id = input("Enter ID of employee to update: ")

    if not os.path.isfile(DATA_FILE):
        print("Employee database does not exist.")
        return

    with open(DATA_FILE, "r", newline="") as f:
        employee_list = list(csv.reader(f))

    found = False

    for emp in employee_list:

        if emp[0] == emp_id:

            print("Current Record:", emp)

            emp[1] = input("Enter updated name: ")
            emp[2] = input("Enter updated department: ")
            emp[3] = input("Enter updated salary: ")

            found = True
            break

    if found:
        with open(DATA_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(employee_list)

        print("Employee record modified successfully!")

    else:
        print("No employee found with this ID.")


# Function to remove an employee
def remove_employee():

    emp_id = input("Enter ID of employee to delete: ")

    if not os.path.isfile(DATA_FILE):
        print("Employee database does not exist.")
        return

    with open(DATA_FILE, "r", newline="") as f:
        employee_list = list(csv.reader(f))

    new_list = []

    for emp in employee_list:
        if emp[0] != emp_id:
            new_list.append(emp)

    if len(new_list) == len(employee_list):
        print("Employee ID does not exist.")
        return

    with open(DATA_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(new_list)

    print("Employee deleted successfully!")


# Main menu
def main():

    while True:

        print("\n===== EMPLOYEE RECORD SYSTEM =====")
        print("1. Insert Employee")
        print("2. Display Employees")
        print("3. Modify Employee")
        print("4. Remove Employee")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            insert_employee()

        elif choice == "2":
            view_employees()

        elif choice == "3":
            modify_employee()

        elif choice == "4":
            remove_employee()

        elif choice == "5":
            print("Exiting Employee Management System...")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
