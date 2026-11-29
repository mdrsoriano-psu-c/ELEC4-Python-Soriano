
# Full Name: MICA DANIELLE R. SORIANO
# Section: IV-BSIT C
# Course: ELEC 4 - Python Programming
# Activity: P1 - Student Grade Calculator
# Date: November 29, 2026

PASSING_GRADE = 75


# Accept and validate grades.
def enter_grades():
    grades = []

    while True:
        try:
            count = int(input("How many subjects? "))

            if count > 0:
                break

            print("Number of subjects must be greater than zero.")

        except ValueError:
            print("Please enter a valid whole number.")

    while len(grades) < count:
        try:
            grade = float(input(f"Enter grade {len(grades) + 1}: "))

            if 0 <= grade <= 100:
                grades.append(grade)
            else:
                print("Invalid grade. Enter a value from 0 to 100.")

        except ValueError:
            print("Invalid input. Numbers only.")

    return grades


# Calculate the average grade.
def calculate_average(grades):
    return sum(grades) / len(grades)


# Find the highest grade.
def find_highest(grades):
    return max(grades)


# Find the lowest grade.
def find_lowest(grades):
    return min(grades)


# Determine the student's status.
def check_status(grades):
    if calculate_average(grades) >= PASSING_GRADE:
        return "PASSED"

    return "FAILED"


# Display the grade report.
def display_report(grades):
    if not grades:
        print("No grades recorded. Please enter grades first.")
        return

    print("\n========================================")
    print("          ACADEMIC GRADE REPORT")
    print("========================================")
    print("Name: MICA DANIELLE R. SORIANO")
    print("Section: IV-BSIT C")
    print("----------------------------------------")
    print(f"Recorded Grades: {grades}")
    print(f"Total Subjects: {len(grades)}")
    print(f"Average Grade: {calculate_average(grades):.2f}")
    print(f"Highest Grade: {find_highest(grades):.2f}")
    print(f"Lowest Grade: {find_lowest(grades):.2f}")
    print(f"Status: {check_status(grades)}")
    print("========================================")


# Display the main menu.
def show_menu():
    print("\n========================================")
    print("        STUDENT GRADE CALCULATOR")
    print("========================================")
    print("Name: MICA DANIELLE R. SORIANO")
    print("Section: IV-BSIT C")
    print("Course: ELEC 4 - Python Programming")
    print("Activity: P1")
    print("----------------------------------------")
    print("1. Input Student Grades")
    print("2. View Grade Report")
    print("3. Exit")
    print("----------------------------------------")


# Main program.
def main():
    grades = []

    while True:
        show_menu()

        choice = input("Choose an option: ").strip()

        if choice == "1":
            grades = enter_grades()
            print("Student grades successfully saved.")

        elif choice == "2":
            display_report(grades)

        elif choice == "3":
            print("Thank you for using the Grade Calculator!")
            break

        else:
            print("Invalid option. Please select again.")


if __name__ == "__main__":
    main()


# Local and Global Variables:
# A local variable is created inside a function and is limited
# to that function's scope.
# The grades variable inside main() is an example of a local variable.
# A global variable is defined outside functions at the module level.
# PASSING_GRADE is a global constant used to determine the passing status.
