
import sqlite3



def connect_db():
    connection = sqlite3.connect("student.db")
    return connection



def create_tables():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS student (
            student_id INTEGER PRIMARY KEY AUTOINCREMENT,
            Name TEXT UNIQUE NOT NULL,
            Address TEXT NOT NULL,
            Age INTEGER
        )
    """)

    connection.commit()
    connection.close()



def add_student():
    name = input("Enter student name: ")
    address = input("Enter student address: ")
    age = int(input("Enter student age: "))

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO student (Name, Address, Age)
        VALUES (?, ?, ?)
    """, (name, address, age))

    connection.commit()
    connection.close()

    print("Student added successfully!")



def view_students():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM student")

    students = cursor.fetchall()

    for student in students:
        print(student)

    connection.close()



def search_student():
    student_id = int(input("Enter student ID: "))

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM student WHERE student_id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    print(student)

    connection.close()



def update_student():
    student_id = int(input("Enter student ID: "))

    name = input("Enter new name: ")
    address = input("Enter new address: ")
    age = int(input("Enter new age: "))

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE student
        SET Name = ?, Address = ?, Age = ?
        WHERE student_id = ?
    """, (name, address, age, student_id))

    connection.commit()
    connection.close()

    print("Student updated successfully!")



def delete_student():
    student_id = int(input("Enter student ID to delete: "))

    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM student WHERE student_id = ?",
        (student_id,)
    )

    connection.commit()
    connection.close()

    print("Student deleted successfully!")



def main_menu():

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice!")



if __name__ == "__main__":
    create_tables()
    main_menu()
