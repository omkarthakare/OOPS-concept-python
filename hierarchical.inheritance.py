class vehicle:
    def vehicle_info(self):
        print("This is a vehicle.")

class Car(vehicle):
    def car_info(self,name):
        print("This is a car:",name)

class Truck(vehicle):
    def truck_info(self,name):
        print("This is a truck:",name)



#create object of SportsCar
s1 = Car()
s1.vehicle_info()
s1.car_info("BMW")
s2 = Truck()
s2.vehicle_info()
s2.truck_info("Ford")


