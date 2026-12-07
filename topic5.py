# class student:
#     school = "ABC school"
#     count = 0
    
#     def __init__(self, name):
#         self.name = name
#         student.count += 1
        
# s1 = student("Alex")
# s2 = student("Luke")

# print(s1.school, s2.school)
# print(student.count)

# student.school = "XYZ school"
# print(student.count)

# s1.school = "Mine"
# print(s1.school)
# print(s2.school)
# print(student.school)
# print(s1.__dict__)

# class Employee:
#     company = "Technalogia"
#     total_employees = 0
    
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary
#         Employee.total_employees += 1
        
# e1 = Employee("A", 50000)
# e2 = Employee("B", 60000)
# e3 = Employee("C", 70000)

# print(Employee.total_employees)
# print(e1.company, e2.company, e3.company, Employee.company)

# e1.company = "Freelance" # since we are changing the company name for e1 it will create a new instance variable for e1 and will not change the class var.
# Employee.company = "TechCorp"
# print(e1.company, e2.company, e3.company, Employee.company)
# print(e1.__dict__)

class BadEmployee:
    company = "TechCorp"
    total_employees = 0
    
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        self.total_employees += 1
        
b1 = BadEmployee("A", 50000)
b2 = BadEmployee("B", 60000)

print(BadEmployee.total_employees) 
print(b1.__dict__)