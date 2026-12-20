# Full Name: MICA DANIELLE R. SORIANO
# Section: IV-BSIT C
# Course: ELEC 4 - Python Programming
# Activity: P5 - Student Information File System
# Date: December 20, 2026

import csv
from pathlib import Path

FILE_NAME = Path(__file__).with_name("students.txt")


# Load existing student records
def load_records():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return list(csv.reader(file))

    except FileNotFoundError:
        return []


# Save student records
def save_records(students):
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerows(students)


# Find a student using their ID
def find_student(students, student_id):
    for student in students:
        if student[0].lower() == student_id.lower():
            return student
    return None

# Display individual student information
def show_student(student):
    print("------------------------------")
    print("Student ID:", student[0])
    print("Full Name:", student[1])
    print("Course/Section:", student[2])
    print("General Average:", student[3])


# Add a student
def add_student(students):
    student_id = input("Enter student ID: ").strip()

    if find_student(students, student_id):
        print("Student ID already exists.")
        return

    name = input("Enter full name: ").strip()
    section = input("Enter course and section: ").strip()

    if not student_id or not name or not section:
        print("All fields are required.")
        return

    try:
        average = float(input("Enter general average: "))

        if not 0 <= average <= 100:
            raise ValueError

        students.append([
            student_id,
            name,
            section,
            f"{average:.2f}"
        ])

        save_records(students)
        print("Student record successfully saved!")

    except ValueError:
        print("Invalid average. Enter a number from 0 to 100.")


# Display all students
def display_students(students):
    if not students:
        print("No student records found.")
        return

    print("\n====== STUDENT RECORDS ======")

    for student in students:
        show_student(student)

    print("Total Students:", len(students))


# Search for a student
def search_student(students):
    student_id = input("Enter student ID to search: ").strip()

    student = find_student(students, student_id)

    if student:
        print("\nStudent found!")
        show_student(student)

    else:
        print("Student not found.")


# Update student information
def update_student(students):
    student_id = input("Enter student ID to update: ").strip()

    student = find_student(students, student_id)

    if not student:
        print("Student not found.")
        return

    print("\nCurrent Student Information:")
    show_student(student)

    name = input("Enter new full name: ").strip()
    section = input("Enter new course and section: ").strip()

    if not name or not section:
        print("All fields are required.")
        return

    try:
        average = float(input("Enter new general average: "))

        if not 0 <= average <= 100:
            raise ValueError

        student[1] = name
        student[2] = section
        student[3] = f"{average:.2f}"

        save_records(students)

        print("\nStudent information successfully updated!")
        show_student(student)

    except ValueError:
        print("Invalid average. Enter a number from 0 to 100.")


# Main program
students = load_records()

print("========================================")
print("   STUDENT INFORMATION FILE SYSTEM")
print("========================================")
print("Name: MICA DANIELLE R. SORIANO")
print("Section: IV-BSIT C")
print("Activity: P5")
print("========================================")

while True:
    print("\n========== MAIN MENU ==========")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student(students)

    elif choice == "2":
        display_students(students)

    elif choice == "3":
        search_student(students)

    elif choice == "4":
        update_student(students)

    elif choice == "5":
        print("Program closed. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")