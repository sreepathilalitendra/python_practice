
# Day 87: Python Unit Testing

import unittest


# Example 1: Addition

def add(a, b):
    return a + b


# Example 2: Subtraction

def subtract(a, b):
    return a - b


# Example 3: Multiplication

def multiply(a, b):
    return a * b


# Example 4: Division

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")

    return a / b


# Test cases

class TestCalculator(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(add(10, 20), 30)

    def test_subtraction(self):
        self.assertEqual(subtract(30, 10), 20)

    def test_multiplication(self):
        self.assertEqual(multiply(5, 4), 20)

    def test_division(self):
        self.assertEqual(divide(20, 5), 4)

    def test_division_by_zero(self):
        with self.assertRaises(ValueError):
            divide(10, 0)


if __name__ == "__main__":
    unittest.main()



import sqlite3
import unittest


def create_database(connection):
    connection.execute("""
        CREATE TABLE students (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            course TEXT NOT NULL
        )
    """)


def add_student(connection, name, course):
    connection.execute(
        "INSERT INTO students (name, course) VALUES (?, ?)",
        (name, course)
    )
    connection.commit()


def get_students(connection):
    return connection.execute(
        "SELECT name, course FROM students"
    ).fetchall()


class TestStudentDatabase(unittest.TestCase):

    def setUp(self):
        self.connection = sqlite3.connect(":memory:")
        create_database(self.connection)

    def tearDown(self):
        self.connection.close()

    def test_add_student(self):
        add_student(
            self.connection,
            "Lalitendra",
            "Computer Science"
        )

        students = get_students(self.connection)

        self.assertEqual(len(students), 1)

    def test_student_details(self):
        add_student(
            self.connection,
            "Rahul",
            "Python"
        )

        students = get_students(self.connection)

        self.assertEqual(
            students[0],
            ("Rahul", "Python")
        )


if __name__ == "__main__":
    unittest.main()
