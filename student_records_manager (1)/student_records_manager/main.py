"""Menu-driven Student Records Manager."""
from models import Student, Course
from storage import load_data, save_data


def ask_required(prompt):
    """Ask until the user enters a non-empty value."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty. Please try again.")


def find_by_id(records, record_id):
    return next((item for item in records if item.get("id", "").casefold() == record_id.casefold()), None)


def add_student(data):
    student_id = ask_required("Student ID: ")
    if find_by_id(data["students"], student_id):
        print("A student with that ID already exists.")
        return
    name = ask_required("Student name: ")
    email = input("Email (optional): ").strip()
    phone = input("Phone (optional): ").strip()
    student = Student(student_id, name, email, phone)
    data["students"].append(student.to_dict())
    print("Student added." if save_data(data) else "Student added in memory, but saving failed.")


def list_students(data):
    if not data["students"]:
        print("No students found.")
        return
    print("\n--- Students ---")
    for s in data["students"]:
        courses = ", ".join(s.get("enrolled_courses", [])) or "None"
        print(f"ID: {s.get('id')} | Name: {s.get('name')} | Email: {s.get('email') or '—'} | Phone: {s.get('phone') or '—'} | Courses: {courses}")


def search_students(data):
    term = ask_required("Enter all or part of the student name: ").casefold()
    matches = [s for s in data["students"] if term in s.get("name", "").casefold()]
    if not matches:
        print("No matching students found.")
    else:
        for s in matches:
            print(f"ID: {s.get('id')} | Name: {s.get('name')} | Email: {s.get('email') or '—'} | Phone: {s.get('phone') or '—'}")


def update_student(data):
    student_id = ask_required("Student ID to update: ")
    student = find_by_id(data["students"], student_id)
    if not student:
        print("Student not found.")
        return
    print("Press Enter to keep the current value.")
    for field, label in (("name", "Name"), ("email", "Email"), ("phone", "Phone")):
        value = input(f"{label} [{student.get(field, '')}]: ").strip()
        if value:
            student[field] = value
    print("Student updated." if save_data(data) else "Updated in memory, but saving failed.")


def delete_student(data):
    student_id = ask_required("Student ID to delete: ")
    student = find_by_id(data["students"], student_id)
    if not student:
        print("Student not found.")
        return
    confirm = input(f"Delete {student.get('name')}? (y/n): ").strip().casefold()
    if confirm != "y":
        print("Deletion cancelled.")
        return
    data["students"].remove(student)
    print("Student deleted." if save_data(data) else "Deleted in memory, but saving failed.")


def add_course(data):
    course_id = ask_required("Course ID: ")
    if find_by_id(data["courses"], course_id):
        print("A course with that ID already exists.")
        return
    name = ask_required("Course name: ")
    instructor = input("Instructor (optional): ").strip()
    description = input("Description (optional): ").strip()
    course = Course(course_id, name, instructor, description)
    data["courses"].append(course.to_dict())
    print("Course added." if save_data(data) else "Course added in memory, but saving failed.")


def enroll_student(data):
    student_id = ask_required("Student ID: ")
    student = find_by_id(data["students"], student_id)
    if not student:
        print("Student not found. Add the student first.")
        return
    course_id = ask_required("Course ID: ")
    course = find_by_id(data["courses"], course_id)
    if not course:
        print("Course not found. Add the course first.")
        return
    enrolled = student.setdefault("enrolled_courses", [])
    if course_id in enrolled:
        print("This student is already enrolled in that course.")
        return
    enrolled.append(course_id)
    print("Student enrolled." if save_data(data) else "Enrollment updated in memory, but saving failed.")


def list_courses(data):
    if not data["courses"]:
        print("No courses found.")
        return
    print("\n--- Courses ---")
    for c in data["courses"]:
        print(f"ID: {c.get('id')} | Name: {c.get('name')} | Instructor: {c.get('instructor') or '—'} | Description: {c.get('description') or '—'}")


def show_menu():
    print("\n====== Student Records Manager ======")
    print("1. Add student")
    print("2. List all students")
    print("3. Search students by name")
    print("4. Update student details")
    print("5. Delete student")
    print("6. Add course")
    print("7. Enroll a student in a course")
    print("8. List all courses")
    print("9. Save data")
    print("0. Exit")


def main():
    data = load_data()
    actions = {"1": add_student, "2": list_students, "3": search_students,
               "4": update_student, "5": delete_student, "6": add_course,
               "7": enroll_student, "8": list_courses}
    print("Welcome to Student Records Manager!")
    while True:
        show_menu()
        choice = input("Choose an option (0-9): ").strip()
        if choice == "0":
            save_data(data)
            print("Data saved. Goodbye!")
            break
        if choice == "9":
            print("Data saved." if save_data(data) else "Could not save data.")
        elif choice in actions:
            try:
                actions[choice](data)
            except (EOFError, KeyboardInterrupt):
                print("\nInput cancelled. Returning to menu.")
            except Exception as error:
                # Keep the application running if an unexpected operation error occurs.
                print(f"Something went wrong: {error}. Please try again.")
        else:
            print("Invalid option. Please enter a number from 0 to 9.")


if __name__ == "__main__":
    main()
