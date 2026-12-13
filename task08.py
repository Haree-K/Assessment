# # Encapsulation
# class student:
#     def __init__(self,name,marks):
#         self.__name=name
#         self.__marks=marks
#
#     def update_marks(self,marks):
#         self.__marks=marks
#         print("marks updated successfully")
#
#     def display_details(self):
#         print("Name:",self.__name)
#         print("Marks:",self.__marks)
#
# s1=student("Hari",370)
# s1.display_details()
#
# s2=student("vishva",330)
# s2.display_details()
#
# s2.update_marks(340)
# s2.display_details()
#
# s2.__marks=310
# print("After modification")
# s2.display_details()


# Inheritance
class vehicle:
    def __init__(self, brand,model):
        self.brand=brand
        self.model=model

    def display_vehicle(self):
        print("brand:",self.brand)
        print("model:",self.model)

class car(vehicle):
    def __init__(self,brand,model,seat,fuel):
        super().__init__(brand,model)
        self.seat=seat
        self.fuel=fuel

    def display_car(self):
        self.display_vehicle()
        print("seat:",self.seat)
        print("fuel:",self.fuel)

class bike(vehicle):
    def __init__(self,brand,model,engine_cc,milege):
        super().__init__(brand, model)
        self.engine_cc=engine_cc
        self.milege=milege
    def display_bike(self):
        self.display_vehicle()
        print("engine_cc:",self.engine_cc)
        print("milege:",self.milege)

car1=car("BMW","M4",7,"petrol")

bike1 = bike("Yamaha", "R15", "155cc", "45 km/l")

car1.display_car()
bike1.display_bike()