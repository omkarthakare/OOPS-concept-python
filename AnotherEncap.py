class Employee:
    def __init__(self, emp_id, name, department,salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary

    def display(self):
        print("Employee ID:", self.emp_id)
        print("Employee Name:", self.name)
        print("Department:", self.department)
        print("Salary:",self.salary)
        print()


class EmployeeManagementSystem:
    def __init__(self):
        self.Employeelist = []

    def add_Employee(self, emp_id, name, department,salary):
        employee = Employee(emp_id, name, department,salary)
        self.Employeelist.append(employee)
        print("Employee added successfully!")

    def display_Employees(self):
        if not self.Employeelist:
            print("No Employee records found!")
            return

        for employee in self.Employeelist:
            employee.display()

    def find_Employee(self, emp_id):
        for employee in self.Employeelist:
            if employee.emp_id == emp_id:
                return employee
        return None

    def delete_Employee(self, emp_id):
        for employee in self.Employeelist:
            if employee.emp_id == emp_id:
                self.Employeelist.remove(employee)
                print("Employee deleted successfully!")
                return

        print("Employee not found!")


def main():
    system = EmployeeManagementSystem()

    while True:
        print("\n===== Employee Management System =====")
        print("1. Add Employee")
        print("2. Find Employee")
        print("3. Delete Employee")
        print("4. Display All Employees")
        print("5. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            emp_id = int(input("Enter Employee ID: "))
            name = input("Enter Employee Name: ")
            department = input("Enter Department: ")
            salary = int(input("Enter Salary:"))

            system.add_Employee(emp_id, name, department,salary)

        elif choice == 2:
            emp_id = int(input("Enter Employee ID to find: "))

            employee = system.find_Employee(emp_id)

            if employee:
                employee.display()
            else:
                print("Employee not found!")

        elif choice == 3:
            emp_id = int(input("Enter Employee ID to delete: "))

            system.delete_Employee(emp_id)

        elif choice == 4:
            system.display_Employees()

        elif choice == 5:
            print("Exiting program...")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()