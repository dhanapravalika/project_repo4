class Bank:
    def __init__(self,acc_no,branch,balance):
        self.acc_no=acc_no
        self.balance=balance
        self.branch=branch
    def __add__(self,other):
        return self.balance+other.balance
    def __sub__(self,other):
        return Bank(self.acc_no,self.branch,self.balance - other.balance)
    def __eq__(self,other):
        return self.balance==other.balance
account1=Bank(866767882,"karimnagar",10000)
account2=Bank(988287899,"hyderabad",5000)
account3=Bank(456672889,"delhi",12000)
print(account1+account2)
print(account1-account2+account3)
print(account1==account2)