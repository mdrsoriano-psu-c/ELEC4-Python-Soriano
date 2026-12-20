
# Name: MICA DANIELLE R. SORIANO
# Section: IV-BSIT C
# Activity: P8 - Inheritance and Polymorphism
# Date: December 20, 2026

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print("Role: Person")


class Student(Person):
    def __init__(self, name, age, student_id, section):
        super().__init__(name, age)
        self.student_id = student_id
        self.section = section

    def introduce(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Student ID: {self.student_id}")
        print(f"Section: {self.section}")
        print("Role: Student")


class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def introduce(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Subject: {self.subject}")
        print("Role: Teacher")


print("=" * 45)
print("P8 - INHERITANCE AND POLYMORPHISM")
print("MICA DANIELLE R. SORIANO")
print("Section: IV-BSIT C")
print("=" * 45)

person = Person("Alex Reyes", 22)
student = Student("Anna Reyes", 21, "S001", "IV-BSIT C")
teacher = Teacher("Mark Santos", 35, "Python Programming")

people = [person, student, teacher]

for individual in people:
    individual.introduce()
    print("-" * 45)

print("Program completed successfully.")

# Explanation:
# Inheritance allows Student and Teacher to reuse
# the attributes of the Person class.
# Method overriding allows each subclass to provide
# its own implementation of the introduce() method.
# Polymorphism allows the same method to produce
# different outputs depending on the object.
