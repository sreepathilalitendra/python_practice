
import sqlite3
import unittest


# Challenge 1: Calculate rectangle area

def rectangle_area(length, width):
    return length * width


# Challenge 2: Check positive number

def is_positive(number):
    return number > 0


# Challenge 3: Check empty string

def is_empty(text):
    return len(text) == 0


# Challenge 4: Find largest of two numbers

def largest_number(a, b):
    return max(a, b)


# Challenge 5: Celsius to Fahrenheit

def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


# Challenge 6: Calculator class

class Calculator:

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")

        return a / b


# Challenge 7: Function that raises ValueError

def validate_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")

    return True


# Challenge 8: Create SQLite database and insert student

def create_database(connection):
    connection.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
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


# Challenge 9: Check whether student exists

def student_exists(connection, name):
    result = connection.execute(
        "SELECT id FROM students WHERE name = ?",
        (name,)
    ).fetchone()

    return result is not None


# Challenge 10: Complete testing project

class TestPythonChallenges(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()

        self.connection = sqlite3.connect(":memory:")
        create_database(self.connection)

    def tearDown(self):
        self.connection.close()

    # Challenge 1 test

    def test_rectangle_area(self):
        self.assertEqual(
            rectangle_area(10, 5),
            50
        )

    # Challenge 2 test

    def test_positive_number(self):
        self.assertTrue(is_positive(10))
        self.assertFalse(is_positive(-5))

    # Challenge 3 test

    def test_empty_string(self):
        self.assertTrue(is_empty(""))
        self.assertFalse(is_empty("Python"))

    # Challenge 4 test

    def test_largest_number(self):
        self.assertEqual(
            largest_number(25, 40),
            40
        )

    # Challenge 5 test

    def test_temperature_conversion(self):
        self.assertEqual(
            celsius_to_fahrenheit(0),
            32
        )

    # Challenge 6 tests

    def test_calculator_addition(self):
        self.assertEqual(
            self.calculator.add(10, 20),
            30
        )

    def test_calculator_subtraction(self):
        self.assertEqual(
            self.calculator.subtract(30, 10),
            20
        )

    def test_calculator_multiplication(self):
        self.assertEqual(
            self.calculator.multiply(5, 4),
            20
        )

    def test_calculator_division(self):
        self.assertEqual(
            self.calculator.divide(20, 5),
            4
        )

    # Challenge 7 test

    def test_invalid_age(self):
        with self.assertRaises(ValueError):
            validate_age(-5)

    # Challenge 8 test

    def test_add_student(self):
        add_student(
            self.connection,
            "Lalitendra",
            "Computer Science"
        )

        result = self.connection.execute(
            "SELECT name, course FROM students"
        ).fetchone()

        self.assertEqual(
            result,
            ("Lalitendra", "Computer Science")
        )

    # Challenge 9 test

    def test_student_exists(self):
        add_student(
            self.connection,
            "Rahul",
            "Python"
        )

        self.assertTrue(
            student_exists(self.connection, "Rahul")
        )

        self.assertFalse(
            student_exists(self.connection, "Unknown")
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
