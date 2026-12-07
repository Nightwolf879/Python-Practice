# class Student:
#     def __init__(self, name, marks = 0, city = "Hyderabad"):
#         self.name = name
#         self.marks = marks
#         self.city = city
#         self.subject = []
        
# s1 = Student("Karthik", 87)  # {'name': 'Karthik', 'marks': 87, 'city': 'Hyderabad', 'subject': []}
# s2 = Student("Mark") # {'name': 'Mark', 'marks': 0, 'city': 'Hyderabad', 'subject': []}
# s3 = Student(city = "Delhi", name = "Yash") # {'name': 'Yash', 'marks': 0, 'city': 'Delhi', 'subject': []}

# print(s1.__dict__)
# print(s2.__dict__)
# print(s3.__dict__)

# class Phone:
#     def __init__(self, brand, model, price):
#         self.brand = brand
#         self.model = model
#         self.price = price
#         self.in_stock = True
        
# p1 = Phone("Apple", "iPhone 17 Pro Max", 140000)
# p2 = Phone("Samsung", "Samsung Galaxy S23 Ultra", 120000)
# p3 = Phone("Oneplus", "Oneplus 13R", 40000)

# for p in [p1, p2, p3]:
#     print(f"{p.brand} {p.model} - {p.price}")

class Classroom:
    def __init__(self, name, student=None):
        self.name = name
        self.student = student if student is not None else []
        
c1 = Classroom("Python")
c2 = Classroom("Java")

c1.student.append("Rahul")
print(c2.student)  # ['Raj', 'Remo', 'Rahul'] - This is not expected, but it happens because of mutable default argument
# print(c1.student is c2.student)