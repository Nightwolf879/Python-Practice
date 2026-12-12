# class Engine:
#     def __init__(self, horsepower):
#         self.horsepower = horsepower
        
#     def start(self):
#         print(f"Engine ({self.horsepower} HP)  started")
        
# class Wheel:
#     def __init__(self, size):
#         self.size = size
        
# class Car:
#     def __init__(self, brand, horsepower):
#         self.brand = brand
#         self.engine = Engine(horsepower)
#         self.wheels = [Wheel(17) for _ in range(4)]
        
#     def start(self):
#         print(f"{self.brand} starting...")
#         self.engine.start()
        
#     def info(self):
#         print(f"{self.brand} : {self.engine.horsepower} HP, {len(self.wheels)} wheels")
        
        
# c = Car("Toyota", 150)
# c.start()

# c.info()


# class CPU:
#     def __init__(self, cores):
#         self.cores = cores
        
#     def run(self):
#         print(f"CPU running with {self.cores} cores")
        
# class RAM:
#     def __init__(self, size_gb):
#         self.size_gb = size_gb
        
#     def load(self):
#         print(f"Ram loaded: {self.size_gb} GB RAM")
        
# class Computer:
#     def __init__(self, brand, cores, size_gb):
#         self.brand = brand
#         self.cpu = CPU(cores)
#         self.ram = RAM(size_gb)
        
#     def boot(self):
#         print(f"{self.brand} booting...")
#         self.cpu.run()
#         self.ram.load()
        
#     def specs(self):
#         print(f"{self.brand}: {self.cpu.cores} cores, {self.ram.size_gb} GB RAM")
        
        
# c1 = Computer("Asus", 12, 32)
# c2 = Computer("MSI", 16, 16)

# c1.boot()
# c1.specs()
# print(c1.cpu is c2.cpu)

# c2.boot()
# c2.specs()


class OrderItem:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
        
    def subtotal(self):
        return self.price * self.quantity
    
class Order:
    def __init__(self, order_id):
        self.order_id = order_id
        self.items = []
        
    def add_items(self, name, price, quantity):
        item = OrderItem(name, price, quantity)
        self.items.append(item)
        
    def total(self):
        return sum(item.subtotal() for item in self.items)
    
    def summary(self):
        print(f"Order {self.order_id}")
        
        for item in self.items:
            print(f"{item.name} x{item.quantity} = {item.subtotal()}")
            
        print(f"Total: {self.total()}")
            
            
o1 = Order(101)
o1.add_items("Chicken Biriyani", 329, 2)
o1.add_items("Coke", 60, 3)
o1.add_items("Raita", 40, 1)
o1.summary()

o2 = Order(102)
o2.add_items("Pizza", 299, 1)

print(o1.total(), o2.total())