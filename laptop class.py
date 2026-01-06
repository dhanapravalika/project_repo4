class Laptop:
    def __init__(self, movie_name=None):
        self.movie_name = movie_name

    def gaming(self):
        print("Gaming platform")

    def coding(self):
        print("Coding platform")

    def movies(self):
        if self.movie_name:
            print(f"{self.movie_name} is playing right now")
        else:
            print("No movie selected yet!")
l1 = Laptop("Little Hearts")
l2 = Laptop("Mirai")
l3 = Laptop()
l1.gaming()
l1.movies()
l2.movies()
l3.coding()
