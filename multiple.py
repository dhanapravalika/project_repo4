class Trainer:
    def __init__(self):
        print("This is Trainer class constructor")
    def show(self):
        print("Inside Trainer class")
class Sport:
    def __init__(self):
        print("This is Sport class constructor")

    def show(self):
        print("Inside Sport class")
class Player(Trainer, Sport):
    def __init__(self, name, game):
        self.name = name
        self.game = game
        super().__init__()
        super().show()
    def show_details(self):
        print(f"Player Name: {self.name}, Game: {self.game}")
p1 = Player("Virat", "Cricket")
p1.show_details()
print(Player.mro())
