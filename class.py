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

class Course_info:
    collegeName = "SCOE"
    def __init__(self,name,num):
        self.name = name
        self.num = num

    def showinfo(self):
        print(f"My course is {self.name} of {self.num} years of duration at {self.collegeName}.")

name = input("Enter course name:")
num = int(input("Enter your course duration:"))

c1 = Course_info(name,num)
c1.showinfo()




