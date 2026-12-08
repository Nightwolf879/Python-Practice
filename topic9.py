# class Account:
#     def __init__(self, owner, balance = 0):
#         self.owner = owner
#         self._balance = balance
        
#     def deposit(self, amount):
#         if amount <= 0:
#             raise ValueError("Deposit must be positive")
#         self._balance += amount
        
#     def withdraw(self, amount):
#         if amount > self._balance:
#             raise ValueError("Insufficient funds")
#         self._balance -= amount
        
#     def get_balance(self):
#         return self._balance
    
# a = Account("Raj", 1000)
# a.deposit(500)
# a.withdraw(200)
# print(a.get_balance())

# class Student:
#     def __init__(self, name, marks):
#         self.name = name
#         self.set_marks(marks)
        
#     def set_marks(self, marks):
#         if not 0 <= marks <= 100:
#             raise ValueError("Enter Valid Marks")
#         self._marks = marks
        
#     def get_marks(self):
#         return self._marks
        
# s = Student("Ram", 89)
# s.set_marks(90)
# print(s.get_marks())

# s.set_marks(500)

class Wallet:
    def __init__(self):
        self._balance = 0
        
    def add_money(self, amount):
        if not amount > 0:
            raise ValueError("Amount should be positive")
        self._balance += amount
        
    def spend(self, amount):
        if amount <= 0:
            raise ValueError("Amount should be positive")
        
        if amount > self._balance:
            print("Insufficient Balance")
            return
        self._balance -= amount
        
    def get_balance(self):
        return self._balance
    
w = Wallet()

w.add_money(500)
print(w.get_balance())
    
w.add_money(300)
print(w.get_balance())

w.spend(200)
print(w.get_balance())

w.spend(1000)
print(w.get_balance())