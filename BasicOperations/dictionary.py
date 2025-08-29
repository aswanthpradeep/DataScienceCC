
students = []


def add_student():
    name = input("Enter student's name: ")
    age = input("Enter student's age: ")
    roll_no = input("Enter student's roll number: ")
    dept = input("Enter student's department: ")
    
    student = {
        "name": name,
        "age": age,
        "roll_no": roll_no,
        "dept": dept
    }
    
    students.append(student)
    print("Student added successfully!\n")


def search_student_by_roll():
    roll = input("Enter roll number to search: ")
    found = False
    for student in students:
        if student['roll_no'] == roll:
            print("\n--- Student Details ---")
            print(f"Name: {student['name']}")
            print(f"Age: {student['age']}")
            print(f"Roll No: {student['roll_no']}")
            print(f"Department: {student['dept']}\n")
            found = True
            break
    if not found:
        print("Student not found with that roll number.\n")

def display_all_students():
    if not students:
        print("No students to display.\n")
        return
    print("\n--- All Students ---")
    for idx, student in enumerate(students, 1):
        print(f"\nStudent {idx}:")
        print(f"Name: {student['name']}")
        print(f"Age: {student['age']}")
        print(f"Roll No: {student['roll_no']}")
        print(f"Department: {student['dept']}")
    print()


def main():
    while True:
        print("----- Student Management System -----")
        print("1. Add Student")
        print("2. Search Student by Roll Number")
        print("3. Display All Students")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            add_student()
        elif choice == '2':
            search_student_by_roll()
        elif choice == '3':
            display_all_students()
        elif choice == '4':
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 4.\n")


if __name__ == "__main__":
    main()
