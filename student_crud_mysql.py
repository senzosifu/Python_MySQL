# CSC111 Practical Lab No. 4 (Enhanced with MySQL)
# Student Marks Analysis Project
# Author: [Your Name]
# Student Number: [Your Student Number]

import mysql.connector

# ---------- DATABASE CONNECTION ----------
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",          # change if needed
        password="",          # add your MySQL password
        database="student_marks_db"
    )

# ---------- CRUD OPERATIONS ----------
def add_student():
    db = connect_db()
    cursor = db.cursor()

    first = input("First name: ")
    last = input("Last name: ")
    course = input("Course code: ")
    mark = int(input("Mark: "))

    sql = """
    INSERT INTO students (first_name, last_name, course_code, mark)
    VALUES (%s, %s, %s, %s)
    """
    cursor.execute(sql, (first, last, course, mark))
    db.commit()

    print("Student added successfully.")
    cursor.close()
    db.close()


def display_students():
    db = connect_db()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM students")
    results = cursor.fetchall()

    print("\nSTUDENT MARKS TABLE")
    print("-" * 65)
    print(f"{'ID':<5}{'First Name':<12}{'Last Name':<12}{'Course':<10}{'Mark':<5}")
    print("-" * 65)

    for s in results:
        print(f"{s[0]:<5}{s[1]:<12}{s[2]:<12}{s[3]:<10}{s[4]:<5}")

    cursor.close()
    db.close()


def update_student():
    db = connect_db()
    cursor = db.cursor()

    student_id = int(input("Enter student ID to update: "))
    new_mark = int(input("Enter new mark: "))

    cursor.execute(
        "UPDATE students SET mark = %s WHERE student_id = %s",
        (new_mark, student_id)
    )
    db.commit()

    print("Student updated successfully.")
    cursor.close()
    db.close()


def delete_student():
    db = connect_db()
    cursor = db.cursor()

    student_id = int(input("Enter student ID to delete: "))

    cursor.execute("DELETE FROM students WHERE student_id = %s", (student_id,))
    db.commit()

    print("Student deleted successfully.")
    cursor.close()
    db.close()


# ---------- DATA ANALYSIS ----------
def analyze_data():
    db = connect_db()
    cursor = db.cursor()

    cursor.execute("SELECT mark FROM students")
    marks = [m[0] for m in cursor.fetchall()]

    if not marks:
        print("No data available.")
        return

    avg = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)
    passed = len([m for m in marks if m >= 50])
    failed = len(marks) - passed

    print("\nDATA ANALYSIS RESULTS")
    print("-" * 40)
    print(f"Average Mark: {avg:.2f}")
    print(f"Highest Mark: {highest}")
    print(f"Lowest Mark: {lowest}")
    print(f"Passed Students: {passed}")
    print(f"Failed Students: {failed}")

    cursor.execute("""
        SELECT course_code, AVG(mark), COUNT(*)
        FROM students
        GROUP BY course_code
    """)

    print("\nCourse-wise Statistics:")
    for course, avg_mark, count in cursor.fetchall():
        print(f"{course}: Average = {avg_mark:.2f}, Students = {count}")

    cursor.close()
    db.close()


# ---------- MENU ----------
def menu():
    print("""
1. Display all students
2. Add student
3. Update student mark
4. Delete student
5. Analyze marks
6. Exit
""")


def main():
    while True:
        menu()
        choice = input("Choose an option: ")

        if choice == "1":
            display_students()
        elif choice == "2":
            add_student()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            analyze_data()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
