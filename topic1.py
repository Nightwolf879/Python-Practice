# x = 5
# print(type(x))
# print(x.bit_length())

# a = [1,2,3]
# b = a 
# c = [1,2,3]

# b.append(4)
# print(a)
# print(a == c, a is c)
# print(a is b)
# print(type(10), type(3.14), type("hello"), type(True), type([1,2]), type(None), type(print))

# First Practice Question

# print(dir("hello"))

# s = "hello"

# print(s.upper())
# print(s.lower())
# print(s.replace("h", "A"))

# Practice problem 2 

class Person:
    def __init__(self, name, age, number):
        self.name = name
        self.age = age
        self.number = number
    
    def intro(self):
        print(f"Hi! My name is {self.name}, i am {self.age} years old")
        
    def call(self):
        print(f"Calling {self.name} on {self.number}")

class Restaurant:
    def __init__(self, name, cuisine, location):
        self.name = name
        self.cuisine = cuisine
        self.location = location
        
    def display_info(self):
        print(f"Restaurant Name: {self.name}")
        print(f"Cuisine: {self.cuisine}")
        print(f"Location: {self.location}")
        
    def update_location(self, new_location):
        self.location = new_location
        print(f"Location updated to: {self.location}")

class Food:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
        
    def display_info(self):
        print(f"Food Name: {self.name}")
        print(f"Price: {self.price}")
        print(f"Quantity: {self.quantity}")
        
    def update_price(self, new_price):
        self.price = new_price
        print(f"Price updated to: {self.price}")

class Cart:
    def __init__(self, menu, quantity, price):
        self.menu = menu
        self.quantity = quantity
        self.price = price
        self.total_price = price * quantity
        
    def display_info(self):
        print(f"Menu: {self.menu}")
        print(f"Quantity: {self.quantity}")
        print(f"Total Bill: {self.total_price}")
        
    def total_bill(self):
        self.total_price = self.quantity * self.price
        return self.total_price


p = Person("Ash", 23, "123-456-7890")
p.intro()
p.call()

r = Restaurant("Bawarchi", "Indian", "Gachibowli")
r.display_info()
r.update_location("Hitech City")

f = Food("Chicken Dum Biriyani", 264, 1)
f.display_info()
f.update_price(329)

c = Cart("Chicken Dum Biriyani", 3, 329)
c.display_info()
c.total_bill()