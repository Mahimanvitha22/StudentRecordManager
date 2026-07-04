import re

FILE_NAME = "students.txt"


def validate_email(email):
    pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'
    return re.match(pattern, email)


def add_student():
    try:
        student_id = int(input("Enter Student ID: "))
        name = input("Enter Student Name: ")
        email = input("Enter Student Email: ")

        if not validate_email(email):
            raise ValueError("Invalid Email Format!")

        with open(FILE_NAME, "a") as file:
            file.write(f"{student_id},{name},{email}\n")

        print("Student added successfully!")

    except ValueError as e:
        print("Error:", e)


def view_students():
    try:
        with open(FILE_NAME, "r") as file:
            students = file.readlines()

            if not students:
                print("No student records found.")
                return

            print("\nStudent Records")
            print("-" * 40)

            for student in students:
                student_id, name, email = student.strip().split(",")
                print(f"ID: {student_id}")
                print(f"Name: {name}")
                print(f"Email: {email}")
                print("-" * 40)

    except FileNotFoundError:
        print("No student records file found.")


def main():
    while True:
        print("\n===== Student Record Manager =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                add_student()

            elif choice == 2:
                view_students()

            elif choice == 3:
                print("Exiting program...")
                break

            else:
                print("Please enter a valid choice (1-3).")

        except ValueError:
            print("Invalid input! Please enter a number.")


if __name__ == "__main__":
    main()
