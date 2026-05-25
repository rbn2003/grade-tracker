import sqlite3
from database import create_connection

def add_student (name, email):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO students (name, email) VALUES (?,?)", (name, email))
    conn.commit()
    conn.close()
    print(f"Student {name} added successfully!")

def add_course(course_name, credits):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO courses (course_name, credits) VALUES (?, ?)", (course_name, credits))
    conn.commit()
    conn.close()
    print(f"Course {course_name} added successfully!")

def add_grade(student_id, course_id, grade):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO grades (student_id, course_id, grade) VALUES (?, ?, ?)", (student_id, course_id, grade))
    conn.commit()
    conn.close()
    print(f"Grade {grade} added successfully!")

def calculate_gpa(student_id):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT AVG(g.grade)
        FROM grades g
        WHERE g.student_id = ?
    """, (student_id,))
    gpa = cursor.fetchone()[0]
    conn.close()
    if gpa:
        print(f"GPA for student ID {student_id}: {round(gpa, 2)}")
    else:
        print("No grades found for this student.")

def show_all_students():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    conn.close()
    print("\n--- All Students ---")
    for s in students:
        print(f"ID: {s[0]} | Name: {s[1]} | Email: {s[2]}")

def main():
    while True:
        print("\n--- Grade Tracker Menu ---")
        print("1. Add Student")
        print("2. Add Course")
        print("3. Add Grade")
        print("4. Calculate GPA")
        print("5. Show All Students")
        print("6. Exit")

        choice = input("Choose an option (1-6): ")

        if choice == "1":
            name = input("Enter student name: ")
            email = input("Enter student email: ")
            add_student(name, email)

        elif choice == "2":
            course_name = input("Enter course name: ")
            credits = int(input("Enter credits: "))
            add_course(course_name, credits)

        elif choice == "3":
            student_id = int(input("Enter student ID: "))
            course_id = int(input("Enter course ID: "))
            grade = float(input("Enter grade (0-100): "))
            add_grade(student_id, course_id, grade)

        elif choice == "4":
            student_id = int(input("Enter student ID: "))
            calculate_gpa(student_id)

        elif choice == "5":
            show_all_students()

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid option, try again.")

main()