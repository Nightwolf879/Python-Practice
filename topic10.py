# class Account:
#     def __init__(self, owner, balance, pin):
#         self.owner = owner
#         self._balance = balance
#         self.__pin = pin
        
#     def check_pin(self, pin):
#         return self.__pin == pin
    
# a = Account("Raj", 20000, 2004)

# print(a.owner)
# print(a._balance)
# print(a.check_pin(2004))

# # print(a.__pin)

# print(a.__dict__)

# print(a._Account__pin)

class Employee:
    def __init__(self, name, salary, aadhar):
        self.name = name
        self._salary = salary
        self.__aadhar = aadhar
        
    def show(self):
        print(f"Employee {self.name} - {self._salary} and aadhar {self.__aadhar}")
        
emp = Employee("Ram", 50000, "1234-5687-9101-1121")
emp.show()

print(emp.name)
print(emp._salary)
# print(emp.__aadhar)
print(emp._Employee__aadhar)
print(emp.__dict__)