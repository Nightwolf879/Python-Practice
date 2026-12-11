# class Calc:
#     def add(self, a, b):
#         return a + b
    
#     def add(self, a, b, c = 0): 
#         return a + b + c
    
# c = Calc()
# print(c.add(1, 2, 3))
# print(c.add(1,3))

# Another fix

# class Calc:
#     def add(self, *args):
#         return sum(args)
    
# print(Calc().add(1,2))
# print(Calc().add(1,2,3,4,5))

# class BadGreeter:
#     def greet(self):
#         print("Hello!")
        
#     def greet(self, name):
#         self.name = name
#         print(f"Hello, {self.name}!")
        
# bg = BadGreeter()
# try:
#     bg.greet()
# except TypeError as e:
#     print("Error", e)


# class Greeter:
#     def greet(self, name = None):
#         self.name = name
#         if name is None:
#             print("Hello!")
#         else:
#             print(f"Hello, {self.name}!")
            
# g = Greeter()
# g.greet()
# g.greet("Rajamouli")

class Cart:
    def total(self, *prices):
        return sum(prices)
    
    def describe(self, **details):
        for key, value in details.items():
            print(f"{key}: {value}")
            
c = Cart()

print(c.total(100,250))
print(c.total(10,20,30,40,50))

c.describe(item = "Shoes", colour = "Black", size = 0)
c.describe(item = "Watch", brand = "Casio")