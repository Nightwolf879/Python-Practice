# class Vector:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y
        
#     def __add__(self, other):
#         return Vector(self.x + other.x, self.y + other.y)
    
#     def __sub__(self, other):
#         return Vector(self.x - other.x, self.y - other.y)
    
#     def __mul__(self, scalar):
#         return Vector(self.x * scalar, self.y * scalar)
    
#     def __eq__(self, other):
#         return self.x == other.x and self.y == other.y
    
#     def __str__(self):
#         return f"({self.x}, {self.y})"
    
# v1 = Vector(1, 2)
# v2 = Vector(3, 4)

# print(v1 + v2)
# print(v2 - v1)
# print(v1 * 3)
# print(v1 == Vector(1, 2))

# class Money:
#     def __init__(self, rupees):
#         self.rupees = rupees
        
#     def __add__(self, other):
#         return Money(self.rupees + other.rupees)
    
#     def __sub__(self, other):
#         return Money(self.rupees - other.rupees)
    
#     def __mul__(self, n):
#         return Money(self.rupees * n)
    
#     def __rmul__(self, n):
#         return self * n
    
#     def __eq__(self, other):
#         return self.rupees == other.rupees
    
#     def __lt__(self, other):
#         return self.rupees < other.rupees
    
#     def __str__(self):
#         return f"({self.rupees})"
    
# a = Money(500)
# b = Money(200)

# print(a + b)
# print(a - b)
# print(a * 3)
# print(3 * a)
# print(a == b)
# print(a < b)
# print(a > b)
# print(a, b)

class Fraction:
    def __init__(self, num, den):
        self.num = num
        self.den = den
        
    def __add__(self, other):
        return Fraction(self.num * other.den + other.num * self.den, self.den * other.den)
    
    def __mul__(self, other):
        return Fraction(self.num * other.num, self.den * other.den)
    
    def __eq__(self, other):
        return self.num * other.den == self.den * other.num
    
    def __str__(self):
        return f"({self.num}/{self.den})"
    
    def __repr__(self):
        return f"Fraction({self.num}, {self.den})"
    
f1 = Fraction(1, 2)
f2 = Fraction(1, 3)

print(f1 + f2)
print(f1 * f2)
print(Fraction(1, 2) == Fraction(2, 4))
print([f1, f2])