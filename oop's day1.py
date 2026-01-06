'''class Student:
    def display(self):
        print("Hello I am a student")
#creating an object
s1=Student()
s1.display() '''




'''class Dog():
    def bark(self):
        print("it is barking...")
    def eating(self):
        print("it is eating...")
    def sleeping(self):
        print("it is sleeping")
dog1=Dog()
dog2=Dog()
dog1.eating()
dog2.eating() '''


'''class Car:
    def __init__(self, brand):
        self.brand=brand
car1=Car("Tesla")
print("Car brand:", car1.brand)
del car1
#print(car1.brand) '''


'''class Student:
    def hello(self):
        print("Hello Student")
s = Student()
s.hello()
#deleting class
del Student
#s2 = Student() '''


#instance variables
#creating instance variables
'''class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color
c1 = Car("Tesla", "Red")
c2 = Car("BMW", "Black")
print(c1.brand, c1.color)
print(c2.brand, c2.color) '''


'''#accessing instance variables
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
s1 = Student("dhana", 21)
print("Name:", s1.name)
print("Age:", s1.age) '''


#modifying instance variables
'''class Employee():
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
emp1 = Employee("Dhana", 50000)
print("old salary:", emp1.salary)
emp1.salary = 60000
print("new salary:", emp1.salary) '''


#class variables
#creating class variables
'''class Student:
    school_name = "Z P High school"
    def __init__(self, name):
        self.name = name
s1 = Student("dhana")
s2 = Student("pavani")
print(s1.school_name)
print(s2.school_name) '''

#accessing class variables
'''class Car:
    wheels = 4
    def __init__(self, brand):
        self.brand = brand
c1 = Car("tesla")
print("wheels:", c1.wheels)
print("Access using class name:", Car.wheels) '''

#modifying class variables
'''class Dog:
    species = "Canine"
d1 = Dog()
print("before:", Dog.species)
Dog.species = "mammal"
print("after:", Dog.species) '''


#static method
#bank class calculating interest using static method
'''class Bank:
    @staticmethod
    def calculate_interest(amount, rate, time):
        interest = (amount * rate * time) / 100
        print("interest amount:", interest)
#access using class name
Bank.calculate_interest(10000, 5, 2)
#access using object
account = Bank()
account.calculate_interest(5000, 4, 3) '''


#payment class static method for validation
'''class Payment:
    @staticmethod
    def validate_card(card_number):
        if len(str(card_number)) == 16:
            print("card is valid")
        else:
            print("invalid card")
#accessing using class name
Payment.validate_card(1234567812345678)
Payment.validate_card(98765) '''


#payment class static method for discount calculation
class Payment:
    @staticmethod
    def calculate_discount(amount):
        if amount > 5000:
            discount = amount * 0.10
        else:
            discount = amount * 0.05
        print("Discount Amount:", discount)
#accessing using class name
Payment.calculate_discount(8000)
Payment.calculate_discount(3000)

        
















































