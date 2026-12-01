class Company:
    def get_company_name(self):
        print("In parent class company")
        return "Google"

class Employee(Company):
    def info(self):
        # Calling superclass method using superkey funtion
        c_name = super().get_company_name()
        print("Abc works at",c_name)

# creating object of child class
emp = Employee()
emp.info()
# emp.get_company_name()

