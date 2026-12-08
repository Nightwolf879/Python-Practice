# class Student:
#     def __init__(self, name, marks):
#         Student.is_valid_marks(marks)
#         if not Student.is_valid_marks(marks):
#             raise ValueError("Marks must be between 0 and 100")
#         self.name = name
#         self.marks = marks

        
#     @staticmethod
#     def is_valid_marks(marks):
#         return 0 <= marks <=100
    
#     @staticmethod
#     def grade_for(marks):
#         if marks >= 90:
#             return "A"
#         elif marks >= 75:
#             return "B"
#         else:
#             return "C"
        
# # print(student.is_valid_marks(85))
# # print(student.is_valid_marks(190))
# # print(student.grade_for(97))

# s1 = Student("Rahim", 78)
# print(s1.name, s1.marks)

# s2 = Student("Amit", 150)

class Converter:
    @staticmethod
    def celsius_converter(c):
        return c * 9/5 + 32
    
    @staticmethod
    def km_to_mile(km):
        return km * 0.621371
    
print(Converter.celsius_converter(100))
print(Converter.km_to_mile(10))