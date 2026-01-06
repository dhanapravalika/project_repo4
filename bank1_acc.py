class Bank:
    def __init__(self, acc_no, name, pin, balance=0):
        self.acc_no = acc_no
        self.name = name
        self.__pin = pin
        self.__balance = balance

    def deposit(self, amt):
        self.__balance += amt
        print("Amount deposited.")

    def withdraw(self, amt, pin):
        if pin == self.__pin and amt <= self.__balance:
            self.__balance -= amt
            print("Amount withdrawn.")
        else:
            print("Invalid PIN or insufficient balance.")

    def check_balance(self, pin):
        if pin == self.__pin:
            print("Balance:", self.__balance)
        else:
            print("Wrong PIN.")
b1 = Bank(101, "Alice", 1234, 5000)
b1.deposit(1000)
b1.withdraw(500, 1234)
b1.check_balance(1234)
