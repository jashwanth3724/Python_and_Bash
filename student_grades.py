
# Student Grades Management System

students = {
    "Jashwanth": "A",
    "Venkat": "B",
    "Madhu": "C"
}

while True:

    print("\n--- Student Grades Menu ---")
    print("1. Add New Student")
    print("2. Update Student Grade")
    print("3. Display All Students")
    print("4. Exit")

    choice = input("Enter your choice: ")

    # Add student
    if choice == "1":

        name = input("Enter student name: ")

        if name in students:
            print("Student already exists!")

        else:
            grade = input("Enter student grade: ").upper()
            students[name] = grade
            print("Student added successfully!")

    # Update grade
    elif choice == "2":

        name = input("Enter student name to update: ")

        if name in students:
            grade = input("Enter new grade: ").upper()
            students[name] = grade
            print("Grade updated successfully!")

        else:
            print("Student not found!")

    # Display students
    elif choice == "3":

        print("\nStudent Grades:")

        for name, grade in students.items():
            print(name, ":", grade)

    # Exit
    elif choice == "4":

        print("Exiting Student Grades System.")
        break

    else:
        print("Invalid choice!")
