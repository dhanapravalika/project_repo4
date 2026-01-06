class Bank:
    Bank_name = "UnionBank"

    def set_details(self, name, balance, branch):
        self.name = name
        self.balance = balance
        self.branch = branch

    def get_details(self):
        print(f"Customer_name: {self.name}, Balance_amount: {self.balance}, Bank_name: {self.Bank_name}, Branch: {self.branch}")
    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
            print(f"{amount} debited from your account...")

    def deposit(self, amount):
        self.balance += amount
        print(f"Congratulations! {amount} credited successfully...")

    def check_balance(self):
        print(f"{self.balance} is your current balance...")


# Example usage
customer1 = Bank()
customer1.set_details("Dhana", 1000, "Guntur, Dist: Palnadu")
customer1.get_details()
customer1.withdraw(500)
customer1.deposit(1000)
customer1.check_balance()
customer1.get_details()
