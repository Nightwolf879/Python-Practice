# class Student:
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks
        
#     def is_passed(self):
#         return self.marks >= 40
    
#     def report(self):
#         status = "Passed" if self.is_passed() else "Failed"
#         print(f"{self.name}: {status}")
        
#     def is_better_than(self, other):
#         return self.marks > other.marks
    
    
# s1 = Student("Karthik", 87)
# s2 = Student("Mark", 35)

# s1.report()
# Student.report(s1)
# print(s1.is_better_than(s2))

# class pizza:
#     def __init__(self):
#         self.toppings = []
        
#     def add(self, topping):
#         self.toppings.append(topping)
#         return self
    
# p = pizza().add("cheese").add("tomato").add("mushroom")
# print(p.toppings)

# class Rectangle:
#     def __init__(self, length, width):
#         length = length # self.length = length
#         self.width = width
        
#     def area(); # def area(self):
#         return self.length*self.width
    
#     def perimeter(self):
#         return 2*(length + self.width) # self.length
    
#     def describe(self):
#         print(f"Area: {area()}, Perimeter: {self.perimeter()}") # self.area()
        
# r = Rectangle(4, 5)
# r.describe(r) # r.describe()

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited: {amount}. New balance: {self.balance}")
        
    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew: {amount}. New balance: {self.balance}")
        else:
            print("Insufficient funds or invalid amount.")
            
    def transfer(self, other, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            other.balance += amount
            print(f"Transferred: {amount} to {other.owner}. New Balance: {self.balance}")
        elif amount > self.balance:
            print(f"Insufficient funds to transfer {amount}. Current balance: {self.balance}")
            
    def show(self):
        print(f"Owner: {self.owner}, Balance: {self.balance}")
        
a = BankAccount("A", 1000)
b = BankAccount("B", 500)

a.transfer(b, 300)
a.show()
b.show()

a.transfer(b, 5000)
a.show()
b.show()

a.deposit(200)
a.show()