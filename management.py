# Student Management System

students = []


# Function to add a new student
def add_student():
    print("\n--- Add Student ---")

    student_id = input("Enter Student ID: ")

    # Check if ID already exists
    for student in students:
        if student["ID"] == student_id:
            print("Student ID already exists!")
            return

    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    course = input("Enter Course: ")
    marks = float(input("Enter Marks: "))

    student = {
        "ID": student_id,
        "Name": name,
        "Age": age,
        "Course": course,
        "Marks": marks
    }

    students.append(student)
    print("Student added successfully!")


# Function to view all students
def view_students():
    print("\n--- Student Records ---")

    if len(students) == 0:
        print("No student records found.")
        return

    for student in students:
        print("ID     :", student["ID"])
        print("Name   :", student["Name"])
        print("Age    :", student["Age"])
        print("Course :", student["Course"])
        print("Marks  :", student["Marks"])
        print("-" * 30)


# Function to search for a student
def search_student():
    print("\n--- Search Student ---")
    print("1. Search by ID")
    print("2. Search by Name")

    choice = input("Enter your choice: ")

    if choice == "1":
        student_id = input("Enter Student ID: ")

        for student in students:
            if student["ID"] == student_id:
                print("\nStudent Found!")
                print("ID     :", student["ID"])
                print("Name   :", student["Name"])
                print("Age    :", student["Age"])
                print("Course :", student["Course"])
                print("Marks  :", student["Marks"])
                return

        print("Student not found.")

    elif choice == "2":
        name = input("Enter Student Name: ")

        found = False

        for student in students:
            if student["Name"].lower() == name.lower():
                print("\nStudent Found!")
                print("ID     :", student["ID"])
                print("Name   :", student["Name"])
                print("Age    :", student["Age"])
                print("Course :", student["Course"])
                print("Marks  :", student["Marks"])
                found = True

        if not found:
            print("Student not found.")

    else:
        print("Invalid choice!")


# Function to update student details
def update_student():
    print("\n--- Update Student ---")

    student_id = input("Enter Student ID to update: ")

    for student in students:
        if student["ID"] == student_id:

            print("Leave a field blank if you don't want to change it.")

            name = input("Enter new Name: ")
            age = input("Enter new Age: ")
            course = input("Enter new Course: ")
            marks = input("Enter new Marks: ")

            if name != "":
                student["Name"] = name

            if age != "":
                student["Age"] = int(age)

            if course != "":
                student["Course"] = course

            if marks != "":
                student["Marks"] = float(marks)

            print("Student details updated successfully!")
            return

    print("Student not found.")


# Function to delete a student
def delete_student():
    print("\n--- Delete Student ---")

    student_id = input("Enter Student ID to delete: ")

    for student in students:
        if student["ID"] == student_id:
            students.remove(student)
            print("Student deleted successfully!")
            return

    print("Student not found.")


# Main menu
def main():
    while True:
        print("\n================================")
        print("   STUDENT MANAGEMENT SYSTEM")
        print("================================")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")
        print("================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid choice! Please try again.")


# Start the program
main()
students = [
    {
        "ID": "101",
        "Name": "Rahul",
        "Age": 20,
        "Course": "BCA",
        "Marks": 85
    }
]