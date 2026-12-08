# class student:
#     school = "ABC School"
    
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks
        
#     @classmethod
#     def from_string(cls, text):
#         name, marks = text.split("-")
#         return cls(name, int(marks))
    
#     @classmethod
#     def change_school(cls, new_name):
#         cls.school = new_name
        
# s1 = student("Rahul", 85)
# s2 = student.from_string("Puspa-92")

# print(s2.name, s2.marks)

# student.change_school("XYZ School")
# print(s1.school, s2.school)

class Employee:
    company = "TechCorp"
    count = 0
    
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        Employee.count += 1
        
    @classmethod
    def from_string(cls, text):
        name, salary = text.split("-")
        return cls(name, int(salary))
    
    @classmethod
    def change_company(cls, new_name):
        cls.company = new_name
        
    @classmethod
    def get_count(cls):
        return cls.count
    
e1 = Employee("Priya", 60000)
e2 = Employee.from_string("Rahul-50000")

print(e1.name, e1.salary)
print(e2.name, e2.salary)

Employee.change_company("NewCorp")

print(e1.company, e2.company)
print(Employee.get_count())