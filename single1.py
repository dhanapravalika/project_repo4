class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)   
        self.student_id = student_id
    def show(self):
        self.display()
        print("Student ID:", self.student_id)
s1 = Student("Alice", 20, "S123")
s1.show()
