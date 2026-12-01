# Parent class
class Vehicle:
    def vehicle_info(self):
        print("I am a parent class duniya ka papa")

# child of vehicle
class Car(Vehicle):
    def car_info(self):
        print("I am first child")

# child of car
class Sportscar(Car):
    def sportscar_info(self):
        print("I am child of child")

s1 = Sportscar()

s1.vehicle_info()
s1.car_info()
s1.sportscar_info()
#-------------------------------------------------------------------
# class family:
#     def family_info(self):
#         print("Sansaar")

# class father(family):
#     def father_info(self):
#         print("ka")

# class mother(family):
#     def mother_info(self):
#         print("niyam")

# class son(father, mother):
#     def son_info(self):
#         print("hai")

# s = son()
# s.family_info()
# s.father_info()
# s.mother_info()
# s.son_info()

#---------------------------------------------------------------------
