import sqlite3
import csv

DATABASE_NAME = "student_results.db"


def add_student():
    student_id = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    department = input("Enter Department: ")
    semester = int(input("Enter Semester: "))
    password = input("Create Password: ")

    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    try:
        cursor.execute("""
        INSERT INTO students
        (student_id, name, department, semester, password)
        VALUES (?, ?, ?, ?, ?)
        """, (student_id, name, department, semester, password))

        conn.commit()
        print("\nStudent Added Successfully!")

    except sqlite3.IntegrityError:
        print("\nStudent ID already exists!")

    conn.close()


def view_students():
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    print("\n===== STUDENT LIST =====")

    if not students:
        print("No students found.")

    for student in students:
        print(student)

    conn.close()


def add_marks():
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    student_id = input("Enter Student ID: ")

    print("\n===== SUBJECTS =====")

    cursor.execute("SELECT * FROM subjects")
    subjects = cursor.fetchall()

    for subject in subjects:
        print(subject)

    subject_id = int(input("\nEnter Subject ID: "))
    marks = int(input("Enter Marks: "))

    cursor.execute("""
    SELECT *
    FROM marks
    WHERE student_id = ? AND subject_id = ?
    """, (student_id, subject_id))

    existing_record = cursor.fetchone()

    if existing_record:
        print("\nMarks already exist!")
        print("Use Update Marks instead.")
        conn.close()
        return

    cursor.execute("""
    INSERT INTO marks(student_id, subject_id, marks)
    VALUES (?, ?, ?)
    """, (student_id, subject_id, marks))

    conn.commit()

    print("\nMarks Added Successfully!")

    conn.close()

def view_marks():
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT students.student_id,
           students.name,
           subjects.subject_name,
           marks.marks
    FROM marks
    JOIN students
        ON marks.student_id = students.student_id
    JOIN subjects
        ON marks.subject_id = subjects.subject_id
    """)

    results = cursor.fetchall()

    print("\n===== MARKS LIST =====")

    if not results:
        print("No Marks Found.")

    for row in results:
        print(row)

    conn.close()


def update_marks():
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    student_id = input("Enter Student ID: ")

    print("\n===== SUBJECTS =====")

    cursor.execute("SELECT * FROM subjects")
    subjects = cursor.fetchall()

    for subject in subjects:
        print(subject)

    subject_id = int(input("\nEnter Subject ID: "))
    new_marks = int(input("Enter New Marks: "))

    cursor.execute("""
    UPDATE marks
    SET marks = ?
    WHERE student_id = ? AND subject_id = ?
    """, (new_marks, student_id, subject_id))

    conn.commit()

    if cursor.rowcount > 0:
        print("\nMarks Updated Successfully!")
    else:
        print("\nRecord Not Found!")

    conn.close()


def add_subject():
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    subject_name = input("Enter Subject Name: ")

    try:
        cursor.execute(
            "INSERT INTO subjects(subject_name) VALUES(?)",
            (subject_name,)
        )

        conn.commit()
        print("\nSubject Added Successfully!")

    except sqlite3.IntegrityError:
        print("\nSubject Already Exists!")

    conn.close()


def view_subjects():
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM subjects")
    subjects = cursor.fetchall()

    print("\n===== SUBJECT LIST =====")

    if not subjects:
        print("No Subjects Found.")

    for subject in subjects:
        print(subject)

    conn.close()

def delete_subject():
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    subject_id = int(input("Enter Subject ID to Delete: "))

    cursor.execute("""
    DELETE FROM subjects
    WHERE subject_id = ?
    """, (subject_id,))

    conn.commit()

    if cursor.rowcount > 0:
        print("\nSubject Deleted Successfully!")
    else:
        print("\nSubject Not Found!")

    conn.close()

def delete_student():
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    student_id = input("Enter Student ID to Delete: ")

    cursor.execute("""
    DELETE FROM students
    WHERE student_id = ?
    """, (student_id,))

    conn.commit()

    if cursor.rowcount > 0:
        print("\nStudent Deleted Successfully!")
    else:
        print("\nStudent Not Found!")

    conn.close()

def delete_marks():
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    student_id = input("Enter Student ID: ")

    print("\n===== SUBJECTS =====")

    cursor.execute("SELECT * FROM subjects")
    subjects = cursor.fetchall()

    for subject in subjects:
        print(subject)

    subject_id = int(input("\nEnter Subject ID: "))

    cursor.execute("""
    DELETE FROM marks
    WHERE student_id = ? AND subject_id = ?
    """, (student_id, subject_id))

    conn.commit()

    if cursor.rowcount > 0:
        print("\nMarks Deleted Successfully!")
    else:
        print("\nRecord Not Found!")

    conn.close()

def search_student():
    student_id = input("Enter Student ID to Search: ")

    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM students
    WHERE student_id = ?
    """, (student_id,))

    student = cursor.fetchone()

    print("\n===== SEARCH RESULT =====")

    if student:
        print(student)
    else:
        print("Student Not Found!")

    conn.close()

def search_subject():
    subject_name = input("Enter Subject Name: ")

    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM subjects
    WHERE subject_name = ?
    """, (subject_name,))

    subject = cursor.fetchone()

    print("\n===== SEARCH RESULT =====")

    if subject:
        print(subject)
    else:
        print("Subject Not Found!")

    conn.close()

def generate_report():
    student_id = input("Enter Student ID: ")

    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT name
    FROM students
    WHERE student_id = ?
    """, (student_id,))

    student = cursor.fetchone()

    if not student:
        print("\nStudent Not Found!")
        conn.close()
        return

    student_name = student[0]

    cursor.execute("""
    SELECT subjects.subject_name,
           marks.marks
    FROM marks
    JOIN subjects
        ON marks.subject_id = subjects.subject_id
    WHERE marks.student_id = ?
    """, (student_id,))

    results = cursor.fetchall()

    print("\n===== STUDENT REPORT =====")
    print("Student ID :", student_id)
    print("Name       :", student_name)

    total = 0

    for subject, mark in results:
        print(f"{subject} : {mark}")
        total += mark

    if len(results) > 0:
        percentage = total / len(results)
    else:
        percentage = 0

    print("\nTotal Marks :", total)
    print("Percentage  :", round(percentage, 2), "%")

    conn.close()

def export_to_csv():

    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT students.student_id,
           students.name,
           subjects.subject_name,
           marks.marks
    FROM marks
    JOIN students
        ON marks.student_id = students.student_id
    JOIN subjects
        ON marks.subject_id = subjects.subject_id
    """)

    results = cursor.fetchall()

    with open("student_results.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Student ID",
            "Student Name",
            "Subject",
            "Marks"
        ])

        writer.writerows(results)

    conn.close()

    print("\nCSV File Exported Successfully!")
    print("File Name: student_results.csv")

def admin_menu():

    while True:

        print("\n===== ADMIN MENU =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Add Subject")
        print("4. View Subjects")
        print("5. Add Marks")
        print("6. View Marks")
        print("7. Update Marks")
        print("8. Delete Marks")
        print("9. Delete Student")
        print("10. Delete Subject")
        print("11. Search Student")
        print("12. Search Subject")
        print("13. Student Report Card")
        print("14. Export Results to CSV")
        print("15. Logout")

        choice = input("Enter Choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            add_subject()

        elif choice == "4":
            view_subjects()

        elif choice == "5":
            add_marks()

        elif choice == "6":
            view_marks()

        elif choice == "7":
            update_marks()

        elif choice == "8":
            delete_marks()

        elif choice == "9":
            delete_student()

        elif choice == "10":
            delete_subject()

        elif choice == "11":
            search_student()

        elif choice == "12":
            search_subject()

        elif choice == "13":
            generate_report()

        elif choice == "14":
            export_to_csv()

        elif choice == "15":
            print("Logged Out Successfully")
            break

        else:
            print("Invalid Choice!")


def admin_login():

    username = input("Enter Username: ")
    password = input("Enter Password: ")

    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM admins
    WHERE username=? AND password=?
    """, (username, password))

    admin = cursor.fetchone()

    conn.close()

    if admin:
        print("\nLogin Successful!")
        admin_menu()

    else:
        print("\nInvalid Username or Password!")