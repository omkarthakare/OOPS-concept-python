class Student:
    def __init__(self, roll_no,name,  marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks,"\n")

class StudentManagementSystem:
    def __init__(self):
        self.studentlist = []

    def add_student(self,roll_no, name,  marks):
        student = Student(roll_no,name,  marks)
        self.studentlist.append(student)
        return True

    

    def display_students(self):
        if not self.studentlist:
            print("No student record found")
            return

        for student in self.studentlist:
            student.display()

    def find_student(self,roll_no):
        for student in self.studentlist:
            if student.roll_no == roll_no:
                print("Student roll no of :",student.roll_no)
                return student

        print("Student not found of such roll no")
        return None
    

def main():
    system = StudentManagementSystem()

    system.add_student(69,"Amit",-24)
    system.add_student(44,"Atharva",0)
    system.add_student(55,"Omkar",99)
    student = system.find_student(55)
    student.display()
    # system.display_students()

if __name__ == "__main__":
    main()

# print("Menu" \
#     "1 add stu" \
#     "2 find" \
#     "3 del" \
#     "4 exit")