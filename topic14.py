# class Vehicle:
#     def __init__(self, brand, speed):
#         self.brand = brand
#         self.speed = speed
        
#     def info(self):
#         print(f"{self.brand} at {self.speed} km/h")
        
# class Car(Vehicle):
#     def __init__(self, brand, speed, doors):
#         super().__init__(brand, speed)
#         self.doors = doors
        
#     def info(self):
#         super().info()
#         print(f"Doors: {self.doors}")
        
# c = Car("Porche", 120, 4)
# c.info()

# class Account:
#     def __init__(self, username, plan):
#         self.username = username
#         self.plan = plan
        
#     def describe(self):
#         print(f"{self.username} is on {self.plan} plan")
        
# class KidAccount(Account):
#     def __init__(self, username, age):
#         super().__init__(username, "Kids")
#         self.age = age
        
#     def describe(self):
#         super().describe()
#         print(f"Age: {self.age} , restricted content on")
    
# k = KidAccount("Timmy", 9)
# k.describe()

class Food:
    def __init__(self, name, price):
        self.name = name
        self.price = price
        
class Pizza(Food):
    def __init__(self, name, price, size):
        super().__init__(name, price)
        self.size = size
        
class CheesePizza(Pizza):
    def __init__(self, name, price, size, extra_cheese):
        super().__init__(name, price, size)
        self.extra_cheese = extra_cheese
        
p = CheesePizza("Chicken Delux", 349, "Large", True)
print(p.name, p.price, p.size, p.extra_cheese)