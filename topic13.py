# class Animal:
#     def speak(self):
#         print("Some generic sound")
        
# class Dog(Animal):
#     def speak(self):
#         print("Woof")
        
# class Cat(Animal):
#     def speak(self):
#         print("Meow")
        
# class Fish(Animal):
#     pass

# for pet in [Dog(), Cat(), Fish(), Animal()]:
#     pet.speak()

# class Payment:
#     def pay(self, amount):
#         self.amount = amount
#         print(f"Paying {self.amount}")
        
# class UPIPayment(Payment):
#     def pay(self, amount):
#         self.amount = amount
#         print(f"Paying {self.amount} via UPI")
        
# class CardPayment(Payment):
#     def pay(self, amount):
#         self.amount = amount
#         print(f"Paying {self.amount} via Card")
        
# class CashPayment(Payment):
#     pass

# payments = [UPIPayment(), CardPayment(), CashPayment()]

# for p in payments:
#     p.pay(5000)

class Shape:
    def area(self):
        return 0
    
class Square(Shape):
    def __init__(self, side):
        self.side = side
        
    def area(self):
        return self.side * self.side
    
class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height
        
    def area(self):
        return 1/2 * self.base * self.height
    
class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width
        
    def aera(self):
        pass
    
s = Square(6)
t = Triangle(10,6)
r = Rectangle(8, 4)

print(s.area())
print(t.area())
print(r.area())