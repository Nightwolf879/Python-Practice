# from abc import ABC, abstractmethod

# class Shape(ABC):
#     def __init__(self, name):
#         self.name = name
        
#     @abstractmethod
#     def area(self):
#         pass
    
#     def describe(self):
#         print(f"{self.name} has area {self.area}")
        
# class Square(Shape):
#     def __init__(self, side):
#         super().__init__("Square")
#         self.side = side
    
#     def area(self):
#         return self.side ** 2
    
# class Broken(Shape):
#     pass

# s = Square(4)
# s.describe()

# try:
#     Shape("x")
# except TypeError as e:
#     print("Error: ", e)
    
# try:
#     Broken("y")
# except  TypeError as e:
#     print("Error", e)

# from abc import ABC, abstractmethod

# class Vehicle(ABC):
#     @abstractmethod
#     def fuel_cost(self, distance):
#         pass
    
#     def trip(self, distance):
#         print(f"Trip costs: {self.fuel_cost(distance)}")
        
# class PetrolCar(Vehicle):
#     def fuel_cost(self, distance):
#         return distance * 8
    
# class ElectricCar(Vehicle):
#     def fuel_cost(self, distance):
#         return distance * 2
    
# PetrolCar().trip(100)
# ElectricCar().trip(100)

# try:
#     Vehicle()
# except TypeError as e:
#     print("Error", e)

from abc import ABC, abstractmethod

class Notifier(ABC):
    @abstractmethod
    def send(self, message):
        pass
    
    @abstractmethod
    def channel_name(self):
        pass
    
class EmailNotifier(Notifier):
    def send(self, message):
        print(f"{self.channel_name()} {message}")
        
    def channel_name(self):
        return "Email"
    
class SMSNotifier(Notifier):
    def send(self, message):
        print(f"{self.channel_name()} {message}")
        
    def channel_name(self):
        return "SMS"
    
class BrokenNotifier(Notifier):
    def send(self, message):
        print(message)
        
try:
    BrokenNotifier()
except TypeError as e:
    print("Error", e)
    
for n in [EmailNotifier(), SMSNotifier()]:
    n.send("Hello")