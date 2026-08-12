class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def avg_salary (self):
        avg_s = 0
        for val in self.salary:
            avg_s += val
        print("Hi", Employees.name,  "your avg salary is", avg_s/3)
    
Employees = Employee("Tony", [20, 30, 45])
Employees.avg_salary()
# Employee.avg_salary()