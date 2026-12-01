# class Person:
#     dept = "Computer Science"
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def getAge(self):
#         return self.age

# p1 = Person("Omkar",20)
# p_name = p1.name
# print("Name:", p_name)

# p_age = p1.getAge()
# print("Age:", p_age)

# p_dept = p1.dept
# print("dept:", p_dept)

# class Course_info:
#     collegeName = "SCOE"
#     def __init__(self,name,num):
#         self.name = name
#         self.num = num

#     def showinfo(self):
#         print(f"My course is {self.name} of {self.num} years of duration at {self.collegeName}.")

# name = input("Enter course name:")
# num = int(input("Enter your course duration:"))

# c1 = Course_info(name,num)
# c1.showinfo()


class Calculator:

    def __init__(self,num1,num2):
        self.num1 = num1
        self.num2 = num2

    def add(self):
        print("1.Addition is :",self.num1+self.num2)
    def sub(self):
        print("2.Substraction is :",self.num1-self.num2)
    def mul(self):
        print("3.Multiplication is :",self.num1*self.num2)
    def div(self):
        if self.num2 != 0:
            print("4.Division is :",self.num1/self.num2)
        else:
            print("4.Cannot divide by zero.")

num1 = int(input("Enter first number:"))
num2 = int(input("Enter second number:"))
    
c1 = Calculator(num1,num2)
c1.add()
c1.sub()
c1.mul()
c1.div()


