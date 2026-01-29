class Student:
    def __init__(self, roll, name, course):
        self.roll = roll
        self.name = name
        self.course = course

    def __str__(self):
        return f"{self.roll},{self.name},{self.course}"


def add_student():
    roll = input("Enter Roll No: ")
    name = input("Enter Name: ")
    course = input("Enter Course: ")
    student = Student(roll, name, course)

    with open("students.txt", "a") as f:
        f.write(str(student) + "\n")
    print("✅ Student Added Successfully")


def view_students():
    try:
        with open("students.txt", "r") as f:
            data = f.readlines()
            if not data:
                print("No records found")
            for line in data:
                roll, name, course = line.strip().split(",")
                print(f"Roll: {roll}, Name: {name}, Course: {course}")
    except FileNotFoundError:
        print("No data file found")


def delete_student():
    roll_to_delete = input("Enter Roll No to delete: ")
    found = False

    with open("students.txt", "r") as f:
        lines = f.readlines()

    with open("students.txt", "w") as f:
        for line in lines:
            roll, name, course = line.strip().split(",")
            if roll != roll_to_delete:
                f.write(line)
            else:
                found = True

    if found:
        print("🗑️ Student Deleted")
    else:
        print("Student not found")


def menu():
    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Delete Student")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            delete_student()
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid choice")


menu()
