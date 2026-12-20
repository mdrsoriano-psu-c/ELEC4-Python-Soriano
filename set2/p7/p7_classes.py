
# Name: MICA DANIELLE R. SORIANO
# Section: IV-BSIT C
# Activity: P7 - Classes and Objects
# Date: December 21, 2026

class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.__grade = grade

    def get_grade(self):
        return self.__grade

    def set_grade(self, grade):
        if 0 <= grade <= 100:
            self.__grade = grade
            return True

        print("Invalid grade. Grade must be from 0 to 100.")
        return False

    def update_info(self, name, grade):
        if self.set_grade(grade):
            self.name = name
            print("Student information updated successfully.")

    def display(self):
        print(f"ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Grade: {self.get_grade()}")
        print("-" * 40)


class Subject:
    def __init__(self, code, name):
        self.code = code
        self.name = name


class Section:
    def __init__(self, section_name, subject):
        self.section_name = section_name
        self.subject = subject
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):
        print(f"Section: {self.section_name}")
        print(f"Subject: {self.subject.name}")
        print("-" * 40)

        for student in self.students:
            student.display()


print("=" * 45)
print("P7 - CLASSES AND OBJECTS")
print("MICA DANIELLE R. SORIANO")
print("Section: IV-BSIT C")
print("=" * 45)

subject = Subject("ELEC4", "Python Programming")
section = Section("IV-BSIT C", subject)

student1 = Student("S001", "Anna Reyes", 95)
student2 = Student("S002", "Mark Cruz", 89)
student3 = Student("S003", "Maria Santos", 92)

section.add_student(student1)
section.add_student(student2)
section.add_student(student3)

print("\nORIGINAL STUDENT RECORDS")
section.display_students()

print("\nUPDATE STUDENT INFORMATION")
student2.update_info("Mark Anthony Cruz", 94)

print("\nINVALID GRADE TEST")
student2.set_grade(110)

print("\nUPDATED STUDENT RECORDS")
section.display_students()

print("Program completed successfully.")
