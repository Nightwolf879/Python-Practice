# class Flyer:
#     def move(self):
#         print("flying")
        
# class Swimmer:
#     def move(self):
#         print("Swimming")
        
# class Duck(Swimmer, Flyer):
#     pass

# d = Duck()
# d.move()
# print(Duck.__mro__)

# Diamond Problem

# class A:
#     def hello(self):
#         print("A")
        
# class B(A):
#     def hello(self):
#         print("B")
#         super().hello()
        
# class C(A):
#     def hello(self):
#         print("C")
#         super().hello()
        
# class D(B, C):
#     def hello(self):
#         print("D")
#         super().hello()
        
# D().hello()


# print(D.__mro__)

# class Camera:
#     def use(self):
#         print("Taking a photo")
        
# class Phone:
#     def use(self):
#         print("Making a call")
#         # super().use()
            
# class SmartPhone(Camera, Phone):
#     pass

# class SmartPhone2(Phone, Camera):
#     pass

# s1 = SmartPhone()
# s2 = SmartPhone2()

# s1.use()
# print(SmartPhone.__mro__)

# s2.use()
# print(SmartPhone2.__mro__)

class Appliance:
    def start(self):
        print("Appliance Started")
        
class Heater(Appliance):
    def start(self):
        print("Heater on")
        super().start()
        
class Cooler(Appliance):
    def start(self):
        print("Cooler on")
        super().start()
        
class AirConditioner(Heater, Cooler):
    def start(self):
        print("AC is on")
        super().start()
        
ac = AirConditioner()
ac.start()
print(AirConditioner.__mro__)