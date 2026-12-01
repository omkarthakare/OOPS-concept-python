import math
# class circle:
#     radius = int(input("Enter Radius:"))
#     def area(self):
#         return math.pi * self.radius * self.radius

#     def circumference(self):
#         return 2 * math.pi * self.radius

# c1 = circle()
# c_area = c1.area()
# print("Area of Circle:", c_area)
# c_circumference = c1.circumference()
# print("Circumference of Circle:", c_circumference)


# Inheritance example

class Shape:  # parent class
    def calc_area():
        pass
    def calc_peri():
        pass

class Circle(Shape): # child class

    def __init__(self,r):
        self.r = r

    def calc_area(self):
        return math.pi * (self.r ** 2)

    def calc_peri(self):
        return 2 * math.pi * self.r

r = int(input("enter radius:"))
c1 = Circle(r)
c_area = round(c1.calc_area(),2)
c_peri = c1.calc_peri()

print("Area of circle =",c_area)
print("Perimeter = ",c_peri) 

