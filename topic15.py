# class Shape:
#     def area(self):
#         return 0
    
# class Square(Shape):
#     def __init__(self, side):
#         self.side = side
#     def area(self):
#         return self.side ** 2
    
# class Circle(Shape):
#     def __init__(self, r):
#         self.r = r
#     def area(self):
#         return 3.14 * self.r ** 2
    
# for s in [Square(4), Circle(2)]:
#     print(s.area())

# Duck typing

# class Duck:
#     def speak(self):
#         print("Quack")
        
# class Robot:
#     def speak(self):
#         print("Beep")
        
# def make_it_speak(thing):
#     thing.speak()
    
# make_it_speak(Duck())
# make_it_speak(Robot())
# make_it_speak(5)

# class MP3:
#     def play(self):
#         print("Playing song")
        
# class Video:
#     def play(self):
#         print("Playing video")
        
# class Podcast:
#     def play(self):
#         print("Playing podcast episode")
        
# def start(media):
#     media.play()
    
# for item in [MP3(), Video(), Podcast()]:
#     start(item)
    
# try:
#     start("hello")
# except AttributeError as e:
#     print("Error", e)

class Delivery:
    def cost(self, distance):
        self.distance = 0
    
class BikeDelivery(Delivery):
    def cost(self, distance):
        self.distance = distance
        return 10 * self.distance
    
class TruckDelivery(Delivery):
    def cost(self, distance):
        self.distance = distance
        return 25 * self.distance + 100
    
class DroneDelivery(Delivery):
    def cost(self, distance):
        self.distance = distance
        return 15 * self.distance
    
deliveries = [BikeDelivery(), TruckDelivery(), DroneDelivery()]

for d in deliveries:
    print(d.cost(12))