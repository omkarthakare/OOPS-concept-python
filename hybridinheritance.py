class Vehicle:
    def vehicle_info(self):
        print("This is a vehicle.")

# Hierarchical inheritance
class Car(Vehicle):
    def car_info(self, name):
        print("This is a car:", name)

class Truck(Vehicle):
    def truck_info(self, name):
        print("This is a truck:", name)

# Multiple inheritance
class SportsVehicle(Car, Truck):
    def sports_info(self):
        print("This is a sports vehicle.")

# Object of SportsVehicle
s1 = SportsVehicle()

s1.vehicle_info()
s1.car_info("BMW")
s1.truck_info("Ford")
s1.sports_info()