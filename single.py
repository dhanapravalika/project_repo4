class Animal:
    def __init__(self):
        print("Animal created")

    def animal_info(self):
        print(f"Species: {self.species} and Color: {self.color}")
class Dog(Animal):
    def __init__(self, species, color):
        self.species = species
        self.color = color
        super().__init__()
    def dog_info(self):
        super().animal_info()
d1 = Dog("Labrador", "Brown")
d1.dog_info()
