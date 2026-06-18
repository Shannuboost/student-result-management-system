import sqlite3

DATABASE_NAME = "student_results.db"


def student_login():

    student_id = input("Enter Student ID: ")
    password = input("Enter Password: ")

    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM students
    WHERE student_id = ? AND password = ?
    """, (student_id, password))

    student = cursor.fetchone()

    if student:

        print("\nLogin Successful!")

        cursor.execute("""
        SELECT subjects.subject_name,
               marks.marks
        FROM marks
        JOIN subjects
            ON marks.subject_id = subjects.subject_id
        WHERE marks.student_id = ?
        """, (student_id,))

        results = cursor.fetchall()

        print("\n===== MY RESULTS =====")

        total = 0

        for subject, mark in results:
            print(f"{subject} : {mark}")
            total += mark

        if len(results) > 0:
            percentage = total / len(results)
        else:
            percentage = 0

        print("\nTotal Marks :", total)
        print("Percentage :", round(percentage, 2), "%")

    else:
        print("\nInvalid Student ID or Password!")

    conn.close()