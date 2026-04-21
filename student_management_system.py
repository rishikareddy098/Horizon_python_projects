def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    marks = input("Enter marks: ")

    with open("students.txt", "a") as file:
        file.write(name + "," + roll + "," + marks + "\n")

    print("✅ Student added successfully!\n")


def view_students():
    try:
        with open("students.txt", "r") as file:
            data = file.readlines()

            if not data:
                print("No records found.\n")
                return

            print("\n--- Student Records ---")
            for line in data:
                name, roll, marks = line.strip().split(",")
                print(f"Name: {name}, Roll: {roll}, Marks: {marks}")
            print()

    except FileNotFoundError:
        print("No records found.\n")


def search_student():
    roll_search = input("Enter roll number to search: ")
    found = False

    try:
        with open("students.txt", "r") as file:
            for line in file:
                name, roll, marks = line.strip().split(",")
                if roll == roll_search:
                    print(f"\nFound: Name: {name}, Roll: {roll}, Marks: {marks}\n")
                    found = True
                    break

        if not found:
            print("❌ Student not found.\n")

    except FileNotFoundError:
        print("No records found.\n")


def delete_student():
    roll_delete = input("Enter roll number to delete: ")
    found = False

    try:
        with open("students.txt", "r") as file:
            lines = file.readlines()

        with open("students.txt", "w") as file:
            for line in lines:
                name, roll, marks = line.strip().split(",")
                if roll != roll_delete:
                    file.write(line)
                else:
                    found = True

        if found:
            print("🗑️ Student deleted successfully!\n")
        else:
            print("❌ Student not found.\n")

    except FileNotFoundError:
        print("No records found.\n")


def main():
    while True:
        print("====== Student Management System ======")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_student()
        elif choice == '2':
            view_students()
        elif choice == '3':
            search_student()
        elif choice == '4':
            delete_student()
        elif choice == '5':
            print("Exiting program... 👋")
            break
        else:
            print("Invalid choice! Try again.\n")


# Run the program
main()