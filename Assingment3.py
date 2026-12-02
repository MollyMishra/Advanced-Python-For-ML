
import sqlite3


class EmployeeDB:

    def __init__(self):

        self.conn = sqlite3.connect("employee.db")
        self.cur = self.conn.cursor()

        self.cur.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                age INTEGER,
                department TEXT
            )
        """)

        self.conn.commit()

    # Add employee details
    def add_record(self, emp_name, emp_age, dept):

        sql = """
            INSERT INTO employees (name, age, department)
            VALUES (?, ?, ?)
        """

        self.cur.execute(sql, (emp_name, emp_age, dept))
        self.conn.commit()

        print("Employee added to database successfully!")

    # Show employee details
    def show_records(self):

        self.cur.execute("SELECT * FROM employees")
        data = self.cur.fetchall()

        if not data:
            print("No employee data available.")

        else:
            print("\nEmployee Information:")

            for row in data:
                print(row)

    # Edit employee details
    def edit_record(self, employee_id, emp_name, emp_age, dept):

        sql = """
            UPDATE employees
            SET name = ?, age = ?, department = ?
            WHERE id = ?
        """

        self.cur.execute(
            sql,
            (emp_name, emp_age, dept, employee_id)
        )

        self.conn.commit()

        if self.cur.rowcount != 0:
            print("Employee details updated successfully!")

        else:
            print("No matching employee ID found.")

    # Delete employee record
    def delete_record(self, employee_id):

        self.cur.execute(
            "DELETE FROM employees WHERE id = ?",
            (employee_id,)
        )

        self.conn.commit()

        if self.cur.rowcount != 0:
            print("Employee deleted from database.")

        else:
            print("Employee record not found.")

    # Close database connection
    def disconnect(self):
        self.conn.close()


def main():

    db = EmployeeDB()

    while True:

        print("\n===== EMPLOYEE MANAGEMENT =====")
        print("1. Add New Employee")
        print("2. View All Employees")
        print("3. Edit Employee")
        print("4. Delete Employee")
        print("5. Exit")

        option = input("Choose an operation: ")

        try:

            if option == "1":

                emp_name = input("Enter Employee Name: ")
                emp_age = int(input("Enter Employee Age: "))
                dept = input("Enter Department: ")

                db.add_record(emp_name, emp_age, dept)

            elif option == "2":

                db.show_records()

            elif option == "3":

                employee_id = int(input("Enter ID to update: "))
                emp_name = input("Enter New Name: ")
                emp_age = int(input("Enter New Age: "))
                dept = input("Enter New Department: ")

                db.edit_record(employee_id, emp_name, emp_age, dept)

            elif option == "4":

                employee_id = int(input("Enter ID to delete: "))

                db.delete_record(employee_id)

            elif option == "5":

                print("Closing Employee Database...")
                break

            else:

                print("Invalid option! Please try again.")

        except ValueError:

            print("Invalid input! Enter numeric values for ID and age.")

    db.disconnect()


if __name__ == "__main__":
    main()
