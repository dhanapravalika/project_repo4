class FoodOrder:
    def __init__(self, restaurant, food, card):
        self.restaurant = restaurant
        self.food = food
        self.card = card
    def choosing_restaurant(self):
        print("Restaurant:", self.restaurant)
    def selecting_food(self):
        print("Food:", self.food)
    def payment(self):
        if FoodOrder.card_verification(self.card):
            print("Payment Successful!")
        else:
            print("Invalid Card!")
    @staticmethod
    def card_verification(card):
        return len(str(card)) == 12
order = FoodOrder("Paradise", "Biryani", 123456789012)
order.choosing_restaurant()
order.selecting_food()
order.payment()
