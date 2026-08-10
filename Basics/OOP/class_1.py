class car:

    def __init__(self, year, model, brand, color):
        self.year = year
        self.model = model
        self.brand = brand
        self.color = color

    def drive (self):
        print("Car is driving")

    def stop (self):
        print("Car has stoped")