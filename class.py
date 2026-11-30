class Person:
    dept = "Computer Science"
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def getAge(self):
        return self.age

p1 = Person("Omkar",20)
p_name = p1.name
print("Name:", p_name)

p_age = p1.getAge()
print("Age:", p_age)

p_dept = p1.dept
print("dept:", p_dept)


