
import sqlite3


# Example 1: Connect to database

connection = sqlite3.connect("students.db")

cursor = connection.cursor()

print("Database Connected Successfully")


# Example 2: Create students table

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    course TEXT NOT NULL,
    marks REAL
)
""")

connection.commit()

print("Students Table Ready")


# Example 3: CREATE - Insert student records

def add_student(name, course, marks):

    cursor.execute("""
    INSERT INTO students (name, course, marks)
    VALUES (?, ?, ?)
    """, (name, course, marks))

    connection.commit()

    print("Student Added Successfully")


add_student("Lalitendra", "Diploma CSE", 85.5)
add_student("Rahul", "Diploma CSE", 78.0)
add_student("Arjun", "Diploma ECE", 82.5)


# Example 4: READ - Display all students

def display_students():

    cursor.execute("SELECT * FROM students")

    records = cursor.fetchall()

    print("\nAll Student Records")

    if not records:
        print("No Students Found")
        return

    for student in records:
        print(student)


display_students()


# Example 5: READ - Search student by ID

def search_student(student_id):

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    if student:
        print("\nStudent Found:", student)
    else:
        print("\nStudent Not Found")


search_student(1)


# Example 6: UPDATE - Update student details

def update_student(student_id, new_course, new_marks):

    cursor.execute("""
    UPDATE students
    SET course = ?, marks = ?
    WHERE id = ?
    """, (new_course, new_marks, student_id))

    connection.commit()

    if cursor.rowcount > 0:
        print("\nStudent Updated Successfully")
    else:
        print("\nStudent Not Found")


update_student(1, "Diploma CSE", 92.0)


# Example 7: READ - Display updated records

display_students()


# Example 8: DELETE - Delete a student

def delete_student(student_id):

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    connection.commit()

    if cursor.rowcount > 0:
        print("\nStudent Deleted Successfully")
    else:
        print("\nStudent Not Found")


delete_student(3)


# Example 9: Filter students by marks

cursor.execute("""
SELECT * FROM students
WHERE marks >= ?
""", (80,))

top_students = cursor.fetchall()

print("\nStudents with Marks >= 80")

for student in top_students:
    print(student)


# Example 10: Sort students by marks

cursor.execute("""
SELECT * FROM students
ORDER BY marks DESC
""")

sorted_students = cursor.fetchall()

print("\nStudents Sorted by Marks")

for student in sorted_students:
    print(student)


# Example 11: Count students

cursor.execute("SELECT COUNT(*) FROM students")

total_students = cursor.fetchone()[0]

print("\nTotal Students:", total_students)


# Close database connection

connection.close()

print("\nDatabase Connection Closed")
