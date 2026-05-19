import json


# Student class
class Student:

    # Constructor
    def __init__(self, name):
        self.name = name
        self.courses = {}

    # Add course and grade
    def add_course(self, course, grade):
        self.courses[course] = grade

    # Calculate GPA
    def calculate_gpa(self):

        if len(self.courses) == 0:
            return 0

        total = 0

        # Loop through grades
        for grade in self.courses.values():
            total += grade

        # Return average GPA
        return round(total / len(self.courses), 2)

    # Determine student classification
    def get_classification(self):

        gpa = self.calculate_gpa()

        if gpa >= 80:
            return "First Class"

        elif gpa >= 70:
            return "Second Class Upper"

        elif gpa >= 60:
            return "Second Class Lower"

        elif gpa >= 50:
            return "Third Class"

        else:
            return "Fail"

    # Display student details
    def show_courses(self):

        print("\n==============================")
        print(f"Student Name: {self.name}")

        # Display courses and grades
        for course, grade in self.courses.items():
            print(f"{course}: {grade}")

        print(f"GPA: {self.calculate_gpa()}")
        print(f"Classification: {self.get_classification()}")
        print("==============================")


# List to store students
students = []


# Save students to JSON file
def save_students():

    data = []

    # Convert student objects into dictionaries
    for student in students:

        student_data = {
            "name": student.name,
            "courses": student.courses
        }

        data.append(student_data)

    # Write data into JSON file
    with open("students.json", "w") as file:
        json.dump(data, file, indent=4)


# Load students from JSON file
def load_students():

    # Clear list before loading
    students.clear()

    try:

        # Open JSON file
        with open("students.json", "r") as file:

            data = json.load(file)

            # Recreate student objects
            for item in data:

                student = Student(item["name"])

                student.courses = item["courses"]

                students.append(student)

    # Ignore error if file does not exist
    except FileNotFoundError:
        pass


# Add a new student
def add_student():

    name = input("Enter student name: ")

    student = Student(name)

    # Validate number of courses
    while True:

        try:
            number_of_courses = int(input("Enter number of courses: "))

            if number_of_courses <= 0:
                print("Number of courses must be greater than 0.")
                continue

            break

        except ValueError:
            print("Please enter a valid number.")

    # Add courses and grades
    for i in range(number_of_courses):

        course = input("Enter course name: ")

        
        while True:

            try:
                grade = int(input("Enter grade: "))

                # Validate grade range
                if grade < 0 or grade > 100:
                    print("Grade must be between 0 and 100.")
                    continue

                break

            except ValueError:
                print("Please enter a valid number.")

        student.add_course(course, grade)

    # Add student to list
    students.append(student)

    # Save updated data
    save_students()

    print("Student added successfully!")


# View all students
def view_students():

    if len(students) == 0:
        print("No students found.")
        return

    for student in students:
        student.show_courses()


# Search for a student
def search_student():

    name = input("Enter student name to search: ")

    for student in students:

        if student.name.lower() == name.lower():

            print("\nStudent Found!")
            student.show_courses()
            return

    print("Student not found.")


# Delete a student
def delete_student():

    name = input("Enter student name to delete: ")

    for student in students:

        if student.name.lower() == name.lower():

            students.remove(student)

            save_students()

            print("Student deleted successfully!")

            return

    print("Student not found.")


# Edit student grades
def edit_student():

    name = input("Enter student name to edit: ")

    for student in students:

        if student.name.lower() == name.lower():

            course = input("Enter course name to edit: ")

            if course in student.courses:

                while True:

                    try:
                        new_grade = int(input("Enter new grade: "))

                        if new_grade < 0 or new_grade > 100:
                            print("Grade must be between 0 and 100.")
                            continue

                        break

                    except ValueError:
                        print("Please enter a valid number.")

                # Update grade
                student.courses[course] = new_grade

                # Save changes
                save_students()

                print("Grade updated successfully!")

                return

            else:
                print("Course not found.")
                return

    print("Student not found.")


# Load saved students at startup
load_students()


# Main menu loop
while True:

    print("\n===== STUDENT GPA TRACKER =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Edit Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        edit_student()

    elif choice == "6":
        print("Exiting program...")
        break
    else:
        print("Invalid choice.")
