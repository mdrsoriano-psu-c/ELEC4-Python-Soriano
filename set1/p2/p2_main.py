
# Full Name: MICA DANIELLE R. SORIANO
# Section: IV-BSIT C
# Course: ELEC 4 - Python Programming
# Activity: P2 - Custom Module
# Date: November 29, 2026

import student_utils
from student_utils import find_highest, find_lowest
from datetime import datetime


# Accept the number of subjects.
def get_subject_count():
    while True:
        try:
            count = int(input("How many subjects? "))

            if count > 0:
                return count

            print("Number of subjects must be greater than zero.")

        except ValueError:
            print("Please enter a valid whole number.")


# Collect and validate grades.
def collect_grades(count):
    grades = []

    while len(grades) < count:
        try:
            grade = float(
                input(f"Enter grade {len(grades) + 1}: ")
            )

            if 0 <= grade <= 100:
                grades.append(grade)
            else:
                print("Invalid grade. Enter a value from 0 to 100.")

        except ValueError:
            print("Invalid input. Numbers only.")

    return grades


# Generate an academic grade report.
def display_report(student_name, grades):
    average = student_utils.calculate_average(grades)
    highest = find_highest(grades)
    lowest = find_lowest(grades)
    status = student_utils.check_status(grades)

    report_date = datetime.now().strftime(
        "%B %d, %Y - %I:%M %p"
    )

    print("\n========================================")
    print("          STUDENT GRADE ANALYSIS")
    print("========================================")
    print("Prepared by: MICA DANIELLE R. SORIANO")
    print("Section: IV-BSIT C")
    print(f"Student Name: {student_name}")
    print(f"Date Generated: {report_date}")
    print("----------------------------------------")
    print(f"Recorded Grades: {grades}")
    print(f"Total Subjects: {len(grades)}")
    print("----------------------------------------")
    print(f"Average Grade: {average:.2f}")
    print(f"Highest Grade: {highest:.2f}")
    print(f"Lowest Grade: {lowest:.2f}")
    print(f"Status: {status}")
    print("========================================")


# Main program.
def main():
    print("========================================")
    print("          STUDENT GRADE ANALYZER")
    print("========================================")
    print("Name: MICA DANIELLE R. SORIANO")
    print("Section: IV-BSIT C")
    print("Course: ELEC 4 - Python Programming")
    print("Activity: P2")
    print("----------------------------------------")

    student_name = input("Enter student name: ").strip()
    count = get_subject_count()
    grades = collect_grades(count)

    display_report(student_name, grades)


if __name__ == "__main__":
    main()
