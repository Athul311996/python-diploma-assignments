class Employee:
    def __init__(self, emp_id, name, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary   

    def display(self):
        print(f"ID:{self.emp_id} | Name:{self.name} | "
              f"Department:{self.department} | Salary:{self.salary}")


class EmployeeManagementSystem:
    def __init__(self):
        self.employee = {}

    def add_employee(self):
        emp_id = input("Enter Employee ID: ")

        if emp_id in self.employee:
            print("Employee already exists")
        else:
            name = input("Enter Name: ")
            department = input("Enter Department: ")
            salary = float(input("Enter Salary: "))
            self.employee[emp_id] = Employee(emp_id, name, department, salary)
            print("Employee added successfully")

    def view_employee(self):
        if not self.employee:
            print("No employees found")
        else:
            print("\n--- Employee List ---")
            for emp in self.employee.values():
                emp.display()

    def search_employee(self):
        emp_id = input("Enter Employee ID: ")
        if emp_id in self.employee:
            self.employee[emp_id].display()
        else:
            print("Employee not found")

    def update_salary(self):
        emp_id = input("Enter Employee ID: ")
        if emp_id in self.employee:
            new_salary = float(input("Enter New Salary: "))
            self.employee[emp_id].salary = new_salary
            print("Salary updated successfully")
        else:
            print("Employee not found")

    def delete_employee(self):
        emp_id = input("Enter Employee ID: ")
        if emp_id in self.employee:
            del self.employee[emp_id]
            print("Employee deleted successfully")
        else:
            print("Employee not found")


class Menu(EmployeeManagementSystem):
    ADMIN_USERNAME = "admin"
    ADMIN_PASSWORD = "admin123"

    def login_menu(self):
        while True:
            choice = int(input("""
====== Login Menu ======
1. Admin Login
2. User Login
3. Exit
Enter your choice: """))

            if choice == 1:
                self.admin_login()
            elif choice == 2:
                self.user_menu()
            elif choice == 3:
                print("Exiting program")
                break
            else:
                print("Invalid choice")

    def admin_login(self):
        username = input("Enter Admin Username: ")
        password = input("Enter Admin Password: ")

        if username == self.ADMIN_USERNAME and password == self.ADMIN_PASSWORD:
            print("Admin login successful")
            self.admin_menu()
        else:
            print("Invalid admin credentials")

    def admin_menu(self):
        while True:
            choice = int(input("""
====== Admin Menu ======
1. Add Employee
2. View Employees
3. Search Employee
4. Update Salary
5. Delete Employee
6. Logout
Enter your choice: """))

            if choice == 1:
                self.add_employee()
            elif choice == 2:
                self.view_employee()
            elif choice == 3:
                self.search_employee()
            elif choice == 4:
                self.update_salary()
            elif choice == 5:
                self.delete_employee()
            elif choice == 6:
                print("Admin logged out")
                break
            else:
                print("Invalid choice")

    def user_menu(self):
        while True:
            choice = int(input("""
====== User Menu ======
1. View Employees
2. Search Employee
3. Logout
Enter your choice: """))

            if choice == 1:
                self.view_employee()
            elif choice == 2:
                self.search_employee()
            elif choice == 3:
                print("User logged out")
                break
            else:
                print("Invalid choice")


ems = Menu()
ems.login_menu()
