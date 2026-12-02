
import pandas as pd
import os


class StaffManagement:

    def __init__(self, file="employees.csv"):

        self.file = file
        fields = ["ID", "Name", "Salary"]

        if os.path.isfile(self.file):
            self.df = pd.read_csv(self.file, dtype={"ID": str})
        else:
            self.df = pd.DataFrame(columns=fields)

    # Store data in CSV file
    def store_records(self):
        self.df.to_csv(self.file, index=False)

    # Insert a new employee
    def insert_record(self, emp_id, emp_name, emp_salary):

        if emp_id in self.df["ID"].astype(str).values:
            print("This Employee ID is already registered.")
            return

        record = {
            "ID": emp_id,
            "Name": emp_name,
            "Salary": emp_salary
        }

        self.df.loc[len(self.df)] = record
        self.store_records()

        print("New employee record saved successfully!")

    # Display all employee records
    def show_records(self):

        if self.df.empty:
            print("Employee database is empty.")

        else:
            print("\n===== STAFF DETAILS =====")
            print(self.df.to_string(index=False))

    # Modify an existing employee
    def edit_record(self, emp_id, emp_name, emp_salary):

        match = self.df["ID"].astype(str) == emp_id

        if match.any():

            self.df.loc[match, ["Name", "Salary"]] = [
                emp_name, emp_salary
            ]

            self.store_records()
            print("Employee record updated successfully!")

        else:
            print("No employee found with the given ID.")

    # Remove an employee
    def remove_record(self, emp_id):

        match = self.df["ID"].astype(str) != emp_id

        if not match.all() and not match.any():
            print("Employee ID not found.")
            return

        if match.all():
            print("Employee ID not found.")
            return

        self.df = self.df.loc[match].reset_index(drop=True)
        self.store_records()

        print("Employee record removed successfully!")


def main():

    manager = StaffManagement()

    while True:

        print("\n===== STAFF MANAGEMENT SYSTEM =====")
        print("1. Insert Employee")
        print("2. View Employee Records")
        print("3. Edit Employee Details")
        print("4. Remove Employee")
        print("5. Exit")

        option = input("Enter your choice: ")

        if option == "1":

            emp_id = input("Employee ID: ")
            emp_name = input("Employee Name: ")
            emp_salary = input("Employee Salary: ")

            manager.insert_record(emp_id, emp_name, emp_salary)

        elif option == "2":

            manager.show_records()

        elif option == "3":

            emp_id = input("Enter ID to modify: ")
            emp_name = input("Enter Updated Name: ")
            emp_salary = input("Enter Updated Salary: ")

            manager.edit_record(emp_id, emp_name, emp_salary)

        elif option == "4":

            emp_id = input("Enter ID to remove: ")

            manager.remove_record(emp_id)

        elif option == "5":

            print("Exiting Staff Management System...")
            break

        else:

            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
