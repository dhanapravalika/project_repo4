class OnlineShopping:
    discount_percentage = 10
    def __init__(self, name, ph, city, pin):
        self.name, self.ph, self.city, self.pin = name, ph, city, pin
    @classmethod
    def change_discount_rate(cls, rate):
        cls.discount_percentage = rate

    def choosing_brand(self):
        self.brand = input("Enter brand: ")

    def choosing_item(self):
        self.item = input("Enter item: ")
        self.price = float(input("Enter price: "))
    def payment(self):
        disc = self.price * OnlineShopping.discount_percentage / 100
        print(f"Final Amount: ₹{self.price - disc}")
cust = OnlineShopping("Dhana", "9876543210", "Hyderabad", "500001")
cust.choosing_brand()
cust.choosing_item()
OnlineShopping.change_discount_rate(15)
cust.payment()
