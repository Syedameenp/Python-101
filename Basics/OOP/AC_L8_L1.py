# # ths is a class
# class Student: 
#     name = "Syed"
# # this is an object
# s1 = Student
# print(s1)

# class Student:
#     name = "Syed"
# # specify the what object you need from class
# s1 = Student
# print(s1.name)

# # example
# class Car:
#     brand = "Tata"
#     color = "Dark"

# get_car = Car
# print(get_car.brand, get_car.color)

# constructor

# class Student:

#     # defult constructors
#     def __init__(self):
#         pass

#     # parameterized constructors
#     def __init__(self, name, roll_no):
#         self.name = name
#         self.roll_no = roll_no
# # the data stored in a class in the form of variable is called attributes
# student1 = Student("Ameen", 27) 

# print(student1.name)

# class Student:

#     # class atribute
#     clg_name = "SAIT"

#     def __init__(self, name, roll_no):
#         # object attribute
#         self.name = name
#         self.roll_no = roll_no
# # the data stored in a class in the form of variable is called attributes
# student1 = Student("Ameen", 27) 

# print(student1.name)

# Methods are functions that belong to objects

# class Students: 
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks

# # This function below is a method in the class
#     def avg_marks (self):
#         sum = 0 
#         for val in sum:
#             sum += val
#         print("hi", self.name, "your avg is", sum/3)

# student1 = Students("Tony Stark", [96, 85, 65])
# student1.avg_marks()

# Static method
# are the methods that dont use self parameter (work at class level)


# class Students: 
#     # This is a decorator called @staticmethod 
#     @staticmethod 
#     def hello():
#         print("hello")

#     hello()

# Four Main Pillers of OOPS
# 1. Abstraction
# 2. Encapsulation
# 3. Inhertance
# 4. polymorphism

# Abstraction
# Hiding the implementation details of a class and only showing the essential features to the user.

# Encapsulation
# Wrapping data and functions into a single unit (object).