# 1. Employee Management – Abstraction

from abc import ABC, abstractmethod

class Employee(ABC):

    @abstractmethod
    def calculate_salary(self):
        pass


class FullTimeEmployee(Employee):

    def calculate_salary(self):
        salary = 30000
        print("Full Time Salary:", salary)


class PartTimeEmployee(Employee):

    def calculate_salary(self):
        hours = 80
        rate = 200
        salary = hours * rate
        print("Part Time Salary:", salary)


emp1 = FullTimeEmployee()
emp2 = PartTimeEmployee()

emp1.calculate_salary()
emp2.calculate_salary()


# 2. Online Payment System – Abstraction

from abc import ABC, abstractmethod

class Payment(ABC):

    @abstractmethod
    def make_payment(self):
        pass


class UPI(Payment):

    def make_payment(self):
        print("Payment through UPI")


class CreditCard(Payment):

    def make_payment(self):
        print("Payment through Credit Card")


class NetBanking(Payment):

    def make_payment(self):
        print("Payment through Net Banking")


p1 = UPI()
p2 = CreditCard()
p3 = NetBanking()

p1.make_payment()
p2.make_payment()
p3.make_payment()

# 3. Online Food Delivery – Inheritance

class Delivery:

    def delivery_time(self):
        print("Delivery time is 60 minutes")


class NormalDelivery(Delivery):

    def delivery_time(self):
        print("Normal Delivery: 60 minutes")


class ExpressDelivery(Delivery):

    def delivery_time(self):
        print("Express Delivery: 20 minutes")


d1 = NormalDelivery()
d2 = ExpressDelivery()

d1.delivery_time()
d2.delivery_time()

Express Delivery: 20 minutes


# 4. Electricity Bill – Method Overriding

class Electricity:

    def calculate_bill(self, units):
        pass


class Domestic(Electricity):

    def calculate_bill(self, units):
        rate = 5
        bill = units * rate
        print("Domestic Bill:", bill)


class Commercial(Electricity):

    def calculate_bill(self, units):
        rate = 10
        bill = units * rate
        print("Commercial Bill:", bill)


d1 = Domestic()
d2 = Commercial()

d1.calculate_bill(100)
d2.calculate_bill(100)
