# class CoffeeManhine:
#     def make_coffee(self):
#         self._boil_water()
#         self._grind_beans()
#         self._brew()
#         print("Coffee is ready")
    
#     def _boil_water(self):
#         print("Boiling Water")
        
#     def _grind_beans(self):
#         print("Grinding Beans")
        
#     def _brew(self):
#         print("Brewing")
        
# cm = CoffeeManhine()
# cm.make_coffee()

# class SmartTV:
#     def watch(self, channel):
#         self._power_on()
#         self._connect_wifi()
#         self._tune(channel)
#         print(f"Let's see what's on the {channel}")
        
#     def _power_on(self):
#         print("Powering on the TV")
        
#     def _connect_wifi(self):
#         print("Connecting the wifi")
        
#     def _tune(self, channel):
#         print(f"Tuning to {channel}")
        
# tv = SmartTV()
# tv.watch("News")

class ATM:
    def __init__(self, balance = 5000):
        self._balance = balance
        
    def withdraw(self, amount):
        self._check_card()
        if self._check_balance(amount):
            self._dispense_cash(amount)
        else:
            print(f"Can't withdraw {amount} homie cause you broke")
        
    def _check_card(self):
        print("Card Verified")
        
    def _check_balance(self, amount):
        return self._balance >= amount
    
    def _dispense_cash(self, amount):
        self._balance -= amount
        print(f"dispenses {amount}. Remaining balance: {self._balance}")
        
atm = ATM()
atm.withdraw(2000)
atm.withdraw(9000)