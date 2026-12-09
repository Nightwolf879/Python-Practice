# class Student:
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks
        
#     @property
#     def marks(self):
#         return self._marks
    
#     @marks.setter
#     def marks(self, value):
#         if not 0 <= value <= 100:
#             raise ValueError("Marks must be between 0 and 100")
#         self._marks = value
        
# s = Student("Rahim", 85)
# print(s.marks)
# s.marks = 90
# s.marks = 500
# Student("Amit", 150)

# Read-only and Computed example

# class Circle:
#     def __init__(self, radius):
#         self.radius = radius
        
#     @property
#     def area(self):
#         return 3.14 * self.radius ** 2
    
# c = Circle(5)
# print(c.area)
# c.area = 100

# class Student:
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks
        
#     @property
#     def marks(self):
#         return self._marks
    
#     @marks.setter
#     def marks(self, value):
#         if not 0 <= value <= 100:
#             raise ValueError("Marks must be between 0 to 100")
#         self._marks = value
        
# s = Student("Adraham", 85)
# print(s.marks)
# s.marks = 90
# print(s.marks)

class Circle:
    def __init__(self, radius):
        self.radius = radius
        
    @property
    def radius(self):
        return self._radius
    
    @radius.setter
    def radius(self, value):
        if value <= 0:
            raise ValueError("Value must be Positive")
        self._radius = value
        
    @property
    def area(self):
        return 3.14 * self._radius ** 2
    
c = Circle(5)
print(c.area)

c.radius = 10
print(c.area)

try:
    c.area = 100
except AttributeError as e:
    print("Error", e)