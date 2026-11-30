class circle:
    radius = int(input("Enter Radius:"))
    def area(self):
        return 3.14 * self.radius * self.radius

c1 = circle()
c_area = c1.area()
print("Area of Circle:", c_area)

