from database import create_database
from admin import admin_login
from student import student_login

create_database()

while True:

    print("\n===== STUDENT RESULT MANAGEMENT SYSTEM =====")
    print("1. Admin Login")
    print("2. Student Login")
    print("3. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        admin_login()

    elif choice == "2":
        student_login()

    elif choice == "3":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")