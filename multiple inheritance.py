class Person:
    def _init_(self):
        print("this is person class constructor")
    def show(self):
        print("inside person class")
class Company:
    def _init_(self):
        print("this is company class constructor")
    def show(self):
        print("inside company class")
class Employee(Person,Company):
    def _init_(self,name,salary):
        self.name=name
        self.salary=salary
        super().show()
    def show_details(self):
        print(f"Name:{self.name} and Salary:{self.salary}")
e1 = Employee("dhana",50000)
e1.show_details()
print(Employee.mro())