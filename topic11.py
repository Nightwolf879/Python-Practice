# class Animal:
#     def __init__(self, name):
#         self.name = name
        
#     def eat(self):
#         print(f"{self.name} is eating")
        
# class Dog(Animal):
#     def bark(self):
#         print(f"{self.name} says woof")
        
# class Cat(Animal):
#     def meow(self):
#         print(f"{self.name} says meow")
        
# d = Dog("Bruno")
# d.eat()
# d.bark()

# c = Cat("Wiskers")
# c.eat()
# c.meow()

# print(isinstance(d, Dog))
# print(isinstance(d, Animal))
# print(isinstance(d, Cat))
# print(isinstance(Dog, Animal))

# class Vehicle:
#     def __init__(self, brand, speed):
#         self.brand = brand
#         self.speed = speed
        
#     def drive(self):
#         print(f"I am driving a {self.brand}")
        
# class Car(Vehicle):
#     def honk(self):
#         print(f"{self.brand} goes beep beep")
        
# class Bike(Vehicle):
#     def wheelie(self):
#         print(f"{self.brand} is doing a wheelie")
        
# car = Car("Porche", 120)
# bike = Bike("Yamaha", 90)

# car.drive()
# car.honk()
# bike.drive()
# bike.wheelie()

# try:
#     bike.honk()
# except AttributeError as e:
#     print("Error", e)


class Character:
    def __init__(self, name):
        self.name = name
        self.health = 100
        
    def take_damage(self, amount):
        self.health -= amount
        if self.health <= 0:
            self.health = 0
            print("The Character died from too much damage")
            
class Warrior(Character):
    def swing_sword(self):
        print(f"{self.name} swings the sword")
        
class Mage(Character):
    def cast_spell(self):
        print(f"{self.name} casts a spell")
        
w = Warrior("Maximus Decimus Meridius")
m = Mage("Wanda")

w.take_damage(40)
m.take_damage(150)
print(w.health, m.health)

print(isinstance(w, Character), isinstance(Mage, Character))  # Use 'issubclass(Mage, Character)