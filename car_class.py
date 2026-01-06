class Car:
    def __init__(self, color, brand, model):
        self.color = color
        self.brand = brand
        self.model = model
    def showDetails(self):
        print(f"Brand: {self.brand}, Model: {self.model}, Color: {self.color}")

    def changeColor(self, new_color):
        self.color = new_color
        print("Color changed to:", self.color)
    def travelling(self):
        print(f"The {self.color} {self.brand} {self.model} is travelling on the road.")
car1 = Car("Red", "Tesla", "Model S")
car1.showDetails()
car1.changeColor("Black")
car1.travelling()
