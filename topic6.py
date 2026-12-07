# class Account:
#     def __init__(self, owner, balance=0):
#         self.owner = owner
#         self.balance = balance
        
#     def deposit(self, amount):
#         self.balance += amount
        
#     def is_rich(self, limit=100000):
#         return self.balance > limit
    
#     def summary(self):
#         status = "rich" if self.is_rich() else "not rich"
#         return f"{self.owner}: {self.balance} ({status})"
    
# a = Account("Mr. J", 5000)
# a.deposit(2000)
# print(a.summary())

class Cart:
    def __init__(self):
        self.items = []
        
    def add_item(self, name, price):
        self.items.append((name, price))
        
    def total(self):
        result = 0
        for name, price in self.items:
            result += price
        return result
    
    def summary(self):
        print(f"Number of items on the list: len{self.items}")
        print(f"Total Bill: {self.total()}")
        
        
c = Cart()
c.add_item("Biriyani", 329)
c.add_item("Coke", 60)
c.add_item("Raita", 20)
c.summary()