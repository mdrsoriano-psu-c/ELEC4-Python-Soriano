# Full Name: MICA DANIELLE R. SORIANO
# Section: IV-BSIT C
# Course: ELEC 4 - Python Programming
# Activity: P6 - Recursion Toolkit
# Date: December 20, 2026


# Base case: n == 0
# Recursive call: factorial(n - 1)
def factorial(n):
    if n == 0:
        return 1

    return n * factorial(n - 1)


# Base cases: n == 0 or n == 1
# Recursive calls: fibonacci(n - 1) and fibonacci(n - 2)
def fibonacci(n):
    if n == 0:
        return 0

    if n == 1:
        return 1

    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: n == 0
# Recursive call: sum_numbers(n - 1)
def sum_numbers(n):
    if n == 0:
        return 0

    return n + sum_numbers(n - 1)


# Base cases: empty list or target found
# Recursive call: search(items[1:], target)
def search(items, target):
    if not items:
        return False

    if items[0] == target:
        return True

    return search(items[1:], target)


# Main program
print("===================================")
print("         RECURSION TOOLKIT")
print("===================================")
print("Name: MICA DANIELLE R. SORIANO")
print("Section: IV-BSIT C")
print("Activity: P6")
print("===================================")

while True:
    print("\n========== MAIN MENU ==========")
    print("1. Factorial")
    print("2. Fibonacci")
    print("3. Sum of Numbers")
    print("4. Recursive Search")
    print("5. Exit")

    choice = input("Enter choice: ")

    try:

        if choice == "1":
            n = int(input("Enter a number (0-500): "))

            if 0 <= n <= 500:
                print("Factorial:", factorial(n))
            else:
                print("Please enter a number from 0 to 500.")

        elif choice == "2":
            n = int(input("Enter a Fibonacci index (0-30): "))

            if 0 <= n <= 30:
                print("Fibonacci number:", fibonacci(n))

                sequence = [fibonacci(i) for i in range(n)]
                print("First", n, "terms:", sequence)
            else:
                print("Please enter a number from 0 to 30.")

        elif choice == "3":
            n = int(input("Enter a number (0-500): "))

            if 0 <= n <= 500:
                print("Sum of numbers:", sum_numbers(n))
            else:
                print("Please enter a number from 0 to 500.")

        elif choice == "4":
            items = input("Enter items separated by commas: ").split(",")
            items = [item.strip() for item in items]

            target = input("Enter the item to search: ").strip()

            if len(items) <= 500:
                result = search(items, target)

                print("Search result:", result)

                if result:
                    print("Item found!")
                else:
                    print("Item not found.")
            else:
                print("Too many items.")

        elif choice == "5":
            print("Program closed. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

    except ValueError:
        print("Invalid input. Please enter a whole number.")