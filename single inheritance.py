class Vehicle:
    def _init_(self):
        print("Vehicle created")
    def _vehicle_info(self):
        print(f"Name:{self.name} and Model:{self.model}")
class Car(Vehicle):
    def _init_(self,name,model):
        self.name = name
        self.model = model
        super()._init_()
    def car_info(self):
        super().vehicle_info()
c1 = Car("Audi 553","Audi")
c1.car_info()