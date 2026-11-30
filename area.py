import math
class circle:
    radius = int(input("Enter Radius:"))
    def area(self):
        return math.pi * self.radius * self.radius

    def circumference(self):
        return 2 * math.pi * self.radius

c1 = circle()
c_area = c1.area()
print("Area of Circle:", c_area)
c_circumference = c1.circumference()
print("Circumference of Circle:", c_circumference)



