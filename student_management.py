
import json
import csv
import os


FILE_NAME = "students.json"


def load_students():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except (IOError, ValueError):
        return []


def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


def add_student():
    students = load_students()

    name = input("Enter student name: ")
    age = input("Enter student age: ")
    department = input("Enter department: ")

    student = {
        "name": name,
        "age": age,
        "department": department
    }

    students.append(student)
    save_students(students)

    print("Student added successfully!")


def view_students():
    students = load_students()

    if not students:
        print("No students found!")
        return

    students = sorted(
        students,
        key=lambda student: student["name"].lower()
    )

    for student in students:
        print(student)


def update_student():
    students = load_students()

    name = input("Enter student name to update: ").lower()

    found = False

    for student in students:
        if student["name"].lower() == name:
            student["age"] = input("Enter new age: ")
            student["department"] = input("Enter new department: ")
            found = True
            break

    if found:
        save_students(students)
        print("Student updated successfully!")
    else:
        print("Student not found!")


def delete_student():
    students = load_students()

    name = input("Enter student name to delete: ").lower()

    new_students = [
        student for student in students
        if student["name"].lower() != name
    ]

    if len(new_students) < len(students):
        save_students(new_students)
        print("Student deleted successfully!")
    else:
        print("Student not found!")


def export_csv():
    students = load_students()

    with open("students.csv", "w") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["name", "age", "department"]
        )

        writer.writeheader()
        writer.writerows(students)

    print("CSV file created successfully!")


def main():
    while True:
        print("\nSTUDENT RECORD MANAGEMENT")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Export CSV")
        print("6. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                add_student()

            elif choice == 2:
                view_students()

            elif choice == 3:
                update_student()

            elif choice == 4:
                delete_student()

            elif choice == 5:
                export_csv()

            elif choice == 6:
                print("Thank you!")
                break

            else:
                print("Invalid choice!")

        except ValueError:
            print("Please enter a number!")

        except IOError:
            print("File error occurred!")


main()
