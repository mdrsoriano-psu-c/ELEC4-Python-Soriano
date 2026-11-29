
# Full Name: MICA DANIELLE R. SORIANO
# Section: IV-BSIT C
# Course: ELEC 4 - Python Programming
# Activity: P3 - Student Record Manager
# Date: November 29, 2026


# Add a new student.
def add_student(students, unique_names):
    name = input("Enter student full name: ").strip()
    key = name.casefold()

    if not name:
        print("Student name cannot be empty.")
    elif key in unique_names:
        print("Error: Duplicate student name.")
    else:
        students.append(name)
        unique_names.add(key)
        print(f"Successfully added: {name}")


# Remove an existing student.
def remove_student(students, unique_names):
    name = input("Enter student name to remove: ").strip()
    key = name.casefold()

    if key not in unique_names:
        print("Student not found.")
        return

    for student in students:
        if student.casefold() == key:
            students.remove(student)
            unique_names.remove(key)
            print(f"Successfully removed: {student}")
            return


# Search using a partial student name.
def search_student(students):
    keyword = input("Enter search keyword: ").strip().casefold()

    if not keyword:
        print("Please enter a search keyword.")
        return

    matches = [
        name for name in students
        if keyword in name.casefold()
    ]

    print("\n---------- SEARCH RESULTS ----------")

    if not matches:
        print("No matching students found.")
    else:
        for number, name in enumerate(
            sorted(matches, key=str.casefold), start=1
        ):
            print(f"{number}. {name}")

    print(f"Total matches: {len(matches)}")


# Display all registered students.
def display_students(students):
    print("\n========================================")
    print("          STUDENT DIRECTORY")
    print("========================================")
    print("Prepared by: MICA DANIELLE R. SORIANO")
    print("----------------------------------------")

    if not students:
        print("No registered students.")
    else:
        ordered_names = sorted(students, key=str.casefold)

        for number, name in enumerate(ordered_names, start=1):
            print(f"{number}. {name}")

    print("----------------------------------------")
    print(f"Total Students: {len(students)}")
    print("========================================")


# Display the menu.
def show_menu():
    print("\n========================================")
    print("        STUDENT RECORD MANAGER")
    print("========================================")
    print("Name: MICA DANIELLE R. SORIANO")
    print("Section: IV-BSIT C")
    print("Course: ELEC 4 - Python Programming")
    print("Activity: P3")
    print("----------------------------------------")
    print("1. Add Student")
    print("2. Remove Student")
    print("3. Search Student")
    print("4. Display All Students")
    print("5. Exit")
    print("----------------------------------------")


# Main program.
def main():
    students = []
    unique_names = set()

    while True:
        show_menu()

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_student(students, unique_names)

        elif choice == "2":
            remove_student(students, unique_names)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            display_students(students)

        elif choice == "5":
            print("Thank you for using Student Record Manager!")
            break

        else:
            print("Invalid option. Please select again.")


if __name__ == "__main__":
    main()


# Difference Between List and Set:
# A list is an ordered collection that allows duplicate elements.
# A set is a collection that stores only unique elements.
# The students list preserves the original student names.
# The unique_names set prevents duplicate names regardless of case.
# Both collections are used together to manage student records.
