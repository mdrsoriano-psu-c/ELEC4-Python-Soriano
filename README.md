
# ELEC 4 - Python Programming

## Student Information

- **Full Name:** MICA DANIELLE R. SORIANO
- **Section:** IV-BSIT C
- **Course:** ELEC 4 - Python Programming
- **Submission:** Set 1 and Set 2

## Project Overview

This repository contains my self-paced learning activities in Python Programming. The activities cover Python fundamentals, functions, modules, data structures, exception handling, file handling, recursion, classes, inheritance, and polymorphism.

## Set 1 Activities

| Activity | Description | Folder |
|---|---|---|
| P1 | Grade Calculator | [View P1](set1/p1) |
| P2 | Functions and Modules | [View P2](set1/p2) |
| P3 | Student Record Manager | [View P3](set1/p3) |
| P4 | Exception Handling | [View P4](set1/p4) |

## Set 2 Activities

| Activity | Description | Folder |
|---|---|---|
| P5 | File Handling and Student Records | [View P5](set2/p5) |
| P6 | Recursion | [View P6](set2/p6) |
| P7 | Classes and Objects | [View P7](set2/p7) |
| P8 | Inheritance and Polymorphism | [View P8](set2/p8) |

---

# SET 1

## P1 - Grade Calculator

A Python program that calculates student grades and demonstrates conditional statements, loops, user input, and input validation.

### How to Run

From the repository root:

```powershell
python set1/p1/p1_grade_calculator.py
```

### Screenshots

#### Passed Result

![Passed Result](set1/p1/screenshots/01_passed_result.png)

#### Failed Result

![Failed Result](set1/p1/screenshots/02_failed_result.png)

#### Input Validation

![Input Validation](set1/p1/screenshots/03_input_validation.png)

#### Menu and Exit

![Menu and Exit](set1/p1/screenshots/04_menu_and_exit.png)

---

## P2 - Functions and Modules

This activity demonstrates reusable functions and custom Python modules for generating student grade reports.

### How to Run

```powershell
python set1/p2/p2_main.py
```

### Source Files

- [Main Program](set1/p2/p2_main.py)
- [Student Utilities](set1/p2/student_utils.py)

### Screenshots

#### Grade Report

![Grade Report](set1/p2/screenshots/01_grade_report.png)

#### Failed Report

![Failed Report](set1/p2/screenshots/02_failed_report.png)

#### Input Validation

![Input Validation](set1/p2/screenshots/03_input_validation.png)

---

## P3 - Student Record Manager

A menu-driven student record management program that demonstrates Python data structures and basic record management operations.

### Features

- Add student records
- Prevent duplicate records
- Search student records
- Display student records
- Remove student records
- Validate user input

### How to Run

```powershell
python set1/p3/p3_record_manager.py
```

### Screenshots

#### Add Students

![Add Students](set1/p3/screenshots/01_add_students.png)

#### Duplicate Prevention

![Duplicate Prevention](set1/p3/screenshots/02_duplicate_prevention.png)

#### Search Student

![Search Student](set1/p3/screenshots/03_search_student.png)

#### Display Students

![Display Students](set1/p3/screenshots/04_display_students.png)

#### Remove Student

![Remove Student](set1/p3/screenshots/05_remove_student.png)

#### Student Not Found

![Student Not Found](set1/p3/screenshots/06_student_not_found.png)

#### Invalid Menu and Exit

![Invalid Menu and Exit](set1/p3/screenshots/07_invalid_menu_exit.png)

---

## P4 - Exception Handling

This activity demonstrates exception handling in Python to prevent program crashes caused by invalid input, division by zero, and missing files.

### How to Run

From the repository root:

```powershell
cd set1/p4
python p4_exceptions.py
```

### Sample File

[View Sample File](set1/p4/sample.txt)

### Screenshots

#### Successful Division

![Successful Division](set1/p4/screenshots/01_successful_division.png)

#### Invalid Number

![Invalid Number](set1/p4/screenshots/02_invalid_number.png)

#### Division by Zero

![Division by Zero](set1/p4/screenshots/03_division_by_zero.png)

#### Successful File Read

![Successful File Read](set1/p4/screenshots/04_successful_file_read.png)

#### Missing File

![Missing File](set1/p4/screenshots/05_missing_file.png)

#### Invalid Menu

![Invalid Menu](set1/p4/screenshots/06_invalid_menu.png)

#### Exit Program

![Exit Program](set1/p4/screenshots/07_exit_program.png)

---

# SET 2

## P5 - File Handling and Student Records

A student record management program that uses file handling to save, retrieve, search, and update student information in a text file.

### Features

- Add student records
- Display saved student records
- Search students by ID
- Update student information
- Prevent duplicate student IDs
- Validate student averages
- Preserve records after closing the program

### How to Run

From the repository root:

```powershell
python set2/p5/p5_file_system.py
```

### Data File

[View Student Records](set2/p5/students.txt)

### Screenshots

#### Records Saved

![Records Saved](set2/p5/screenshots/01_records_saved.png)

#### Records Reopened

![Records Reopened](set2/p5/screenshots/02_records_reopened.png)

#### Invalid Average

![Invalid Average](set2/p5/screenshots/03_invalid_average.png)

#### Search Student

![Search Student](set2/p5/screenshots/04_search_student.png)

#### Update Student

![Update Student](set2/p5/screenshots/05_update_student.png)

---

## P6 - Recursion

This activity demonstrates recursive functions using base cases and recursive calls to solve different programming problems.

### Recursive Operations

- Factorial
- Fibonacci
- Sum of numbers
- Recursive search
- Input validation

### How to Run

```powershell
python set2/p6/p6_recursion.py
```

### Screenshots

#### Factorial

![Factorial](set2/p6/screenshots/01_factorial.png)

#### Fibonacci

![Fibonacci](set2/p6/screenshots/02_fibonacci.png)

#### Sum of Numbers

![Sum of Numbers](set2/p6/screenshots/03_sum_numbers.png)

#### Search Found

![Search Found](set2/p6/screenshots/04_search_found.png)

#### Search Not Found

![Search Not Found](set2/p6/screenshots/05_search_not_found.png)

#### Invalid Input

![Invalid Input](set2/p6/screenshots/06_invalid_input.png)

---

## P7 - Classes and Objects

This activity introduces object-oriented programming through Student, Subject, and Section classes.

### Concepts Demonstrated

- Classes and objects
- Constructors
- Attributes and methods
- Encapsulation
- Getter and setter methods
- Student information updates
- Grade validation

### How to Run

```powershell
python set2/p7/p7_classes.py
```

### Screenshots

#### Original Student Records

![Original Student Records](set2/p7/screenshots/01_original_records.png)

#### Updated Records and Grade Validation

![Updated Records](set2/p7/screenshots/02_updated_records.png)

---

## P8 - Inheritance and Polymorphism

This activity demonstrates inheritance and polymorphism using a Person parent class and Student and Teacher subclasses.

### Concepts Demonstrated

- Parent and child classes
- Inheritance
- The super() method
- Method overriding
- Polymorphism

### How to Run

```powershell
python set2/p8/p8_inheritance.py
```

### Screenshots

#### Polymorphism Output

![Polymorphism Output](set2/p8/screenshots/01_polymorphism_output.png)

---

## Technologies Used

- Python 3
- Visual Studio Code
- PowerShell
- Git
- GitHub

## Learning References

- [Python Official Documentation](https://docs.python.org/3/)
- [Python Tutorial](https://docs.python.org/3/tutorial/)

## Author

**MICA DANIELLE R. SORIANO**

IV-BSIT C

ELEC 4 - Python Programming
