class Person:
    def __init__(self, name):
        self.name = name

    def display_person(self):
        print("Name:", self.name)
class Employee:
    def __init__(self, emp_id):
        self.emp_id = emp_id

    def display_employee(self):
        print("Employee ID:", self.emp_id)
class Manager(Person, Employee):
    def __init__(self, name, emp_id, department):
        Person.__init__(self, name)
        Employee.__init__(self, emp_id)
        self.department = department
    def show_details(self):
        self.display_person()
        self.display_employee()
        print("Department:", self.department)
m1 = Manager("Alice", 101, "HR")
m1.show_details()
