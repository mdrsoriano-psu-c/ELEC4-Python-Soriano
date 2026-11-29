
# Full Name: MICA DANIELLE R. SORIANO
# Section: IV-BSIT C
# Course: ELEC 4 - Python Programming
# Activity: P4 - Safe Menu Program
# Date: November 29, 2026


# Perform division with exception handling.
def perform_division():
    print("\n---------- SAFE DIVISION ----------")

    try:
        number1 = float(input("Enter first number: "))
        number2 = float(input("Enter second number: "))

        result = number1 / number2

    except ValueError:
        print("Error: Only numeric values are allowed.")

    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")

    else:
        print(f"Division Result: {result:.2f}")

    finally:
        print("Division operation completed.")


# Read the contents of a text file.
def read_text_file():
    print("\n---------- TEXT FILE READER ----------")

    filename = input("Enter filename: ").strip()

    try:
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()

    except FileNotFoundError:
        print("Error: File does not exist.")

    except PermissionError:
        print("Error: Access to the file is denied.")

    except UnicodeError:
        print("Error: Unable to decode the file.")

    except (OSError, ValueError):
        print("Error: Unable to read the file.")

    else:
        print("\nFile successfully opened.")
        print("File Contents:")
        print(content)

    finally:
        print("File reading operation completed.")


# Display the main menu.
def show_menu():
    print("\n========================================")
    print("            SAFE MENU PROGRAM")
    print("========================================")
    print("Name: MICA DANIELLE R. SORIANO")
    print("Section: IV-BSIT C")
    print("Course: ELEC 4 - Python Programming")
    print("Activity: P4")
    print("----------------------------------------")
    print("1. Divide Two Numbers")
    print("2. Read a Text File")
    print("3. Exit")
    print("----------------------------------------")


# Main program.
def main():
    while True:
        show_menu()

        choice = input("Choose an option: ").strip()

        if choice == "1":
            perform_division()

        elif choice == "2":
            read_text_file()

        elif choice == "3":
            print("Thank you for using the Safe Menu Program!")
            break

        else:
            print("Error: Invalid option. Please try again.")


if __name__ == "__main__":
    try:
        main()

    except (KeyboardInterrupt, EOFError):
        print("\nProgram safely closed.")
