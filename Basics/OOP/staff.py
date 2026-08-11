from abc import ABC, abstractclassmethod

class staff:
    def __init__(self, name, shift):
        self.name = name
        self.shift = shift

    @abstractclassmethod
    def experince(self):
        pass

    def start_working(self):
        print (f"{self.name} starts working at {self.shift} shift")

    def work():
        print(f"{self.name} is working")

class waiter(staff):
    def take_order(self):
        print(f"{self.name} is taking order")

    def work(self):
        self.take_order()

    def experince(self):
        return ("2 years of experince")

class chef(staff):
    def chef(self):
        print(f"{self.name} is cooking food")

    def work(self):
        self.chef

raj = waiter ("Raj", "Morning")
amit = chef ("Amit", "Night")

raj.start_working()

# raj.take_order()
# amit.chef()

# raj.work()
# amit.work()