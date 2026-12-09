# class Animal:
#     def eat(self):
#         print("eating")
        
# class Dog(Animal):
#     def bark(self): # single
#         print("woof")
        
# class Puppy(Dog):
#     def weep(self): # multilevel
#         print("weeping")
        
# class Cat(Animal):
#     def meow(self): # hierarchical
#         print("meow")
        
# class Flyer:
#     def fly(self):
#         print("flying")
        
# class Swimmer:
#     def swim(self):
#         print("swimming")
        
# class Duck(Flyer, Swimmer): # multiple
#     pass
        
        
# p = Puppy()
# p.eat()
# p.bark()
# p.weep()

# d = Duck()
# d.fly()
# d.swim()

# class Device:
#     def __init__(self, name):
#         self.name = name
        
#     def power_on(self):
#         print(f"{self.name} Device powers on")
        
# class AudioDevice(Device):
#     def play(self):
#         print(f"{self.name} Plays a song")
        
# class Speakers(AudioDevice):
#     def set_volume(self, level):
#         self.level = level
#         print(f"{self.name} is set at {self.level}")
        
# s = Speakers("Jbl flip")

# s.power_on()
# s.play()
# s.set_volume(7)

class Person:
    def __init__(self, name):
        self.name = name
        
class Cashier(Person):
    def scan_item(self):
        print(f"{self.name} scans the items")
        
class Manager(Person):
    def approve_refund(self):
        print(f"{self.name} approves the refund")
        
class StoreOwner(Cashier, Manager):
    pass

owner = StoreOwner("Raj")
owner.scan_item()
owner.approve_refund()
print(StoreOwner.__mro__)