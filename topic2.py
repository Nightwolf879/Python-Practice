# class Student:
#     pass

# s1 = Student()
# s2 = Student()

# s1.name = "Raj"
# s2.name = "Remo"
# s1.marks = 89

# print(s1.__dict__)
# print(s2.__dict__)
# print(s1 is s2)
# print(isinstance(s1, Student))

# print(hasattr(s1, "name"))
# print(getattr(s2, "marks", 67))

# class Phone:
#     pass

# p1 = Phone()
# p2 = Phone()
# p3 = Phone()

# p1.brand = "Apple"
# p1.model = "iPhone 1 Pro Max"
# p1.price = 140000

# p2.brand = "Samsung"
# p2.model = "Samsung Galaxy S23 Ultra"
# p2.price = 120000

# p3.brand = "Oneplus"
# p3.model = "Oneplus 13R"
# p3.price = 40000

# for p in [p1, p2, p3]:
#     print(f"{p.brand} {p.model} - {p.price}")

class Product:
    pass

names = ["Pen", "Notebook", "Bag", "bottle"]
prices = [10, 50, 700, 250]

products = []
for n, p in zip(names, prices):
    item = Product()
    item.name = n
    item.price = p
    products.append(item)

for item in products:
    if item.price > 100:
        print(f"{item.name} - {item.price}")