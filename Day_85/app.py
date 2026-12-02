
import sqlite3

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

app = Flask(__name__)
app.secret_key = "development-key-change-before-deployment"

DATABASE = "students.db"


# Database connection
def get_connection():

    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row

    return connection


# Create database table
def create_table():

    with get_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                course TEXT NOT NULL,
                marks REAL NOT NULL
            )
        """)


# Home page - Display students and search
@app.route("/")
def home():

    search = request.args.get("search", "").strip()

    with get_connection() as connection:

        if search:

            students = connection.execute("""
                SELECT * FROM students
                WHERE name LIKE ?
                ORDER BY id DESC
            """, (f"%{search}%",)).fetchall()

        else:

            students = connection.execute("""
                SELECT * FROM students
                ORDER BY id DESC
            """).fetchall()

    return render_template(
        "index.html",
        students=students,
        search=search
    )


# Add student
@app.route("/add", methods=["GET", "POST"])
def add_student():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        course = request.form.get("course", "").strip()
        marks_text = request.form.get("marks", "").strip()

        try:
            marks = float(marks_text)

            if not name or not email or not course:
                raise ValueError

            if not 0 <= marks <= 100:
                raise ValueError

            with get_connection() as connection:

                connection.execute("""
                    INSERT INTO students
                    (name, email, course, marks)
                    VALUES (?, ?, ?, ?)
                """, (name, email, course, marks))

            flash("Student added successfully!")

            return redirect(url_for("home"))

        except ValueError:
            flash("Enter valid details and marks between 0 and 100.")

        except sqlite3.IntegrityError:
            flash("This email is already registered.")

    return render_template("add_student.html")


# Edit student
@app.route("/edit/<int:student_id>", methods=["GET", "POST"])
def edit_student(student_id):

    with get_connection() as connection:

        student = connection.execute(
            "SELECT * FROM students WHERE id = ?",
            (student_id,)
        ).fetchone()

        if student is None:
            return "Student not found", 404

        if request.method == "POST":

            name = request.form.get("name", "").strip()
            email = request.form.get("email", "").strip()
            course = request.form.get("course", "").strip()
            marks_text = request.form.get("marks", "").strip()

            try:
                marks = float(marks_text)

                if not name or not email or not course:
                    raise ValueError

                if not 0 <= marks <= 100:
                    raise ValueError

                connection.execute("""
                    UPDATE students
                    SET name = ?, email = ?, course = ?, marks = ?
                    WHERE id = ?
                """, (name, email, course, marks, student_id))

                flash("Student updated successfully!")

                return redirect(url_for("home"))

            except ValueError:
                flash("Enter valid details and marks between 0 and 100.")

            except sqlite3.IntegrityError:
                flash("This email is already registered.")

    return render_template(
        "edit_student.html",
        student=student
    )


# Delete student
@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):

    with get_connection() as connection:

        connection.execute(
            "DELETE FROM students WHERE id = ?",
            (student_id,)
        )

    flash("Student deleted successfully!")

    return redirect(url_for("home"))


# Start application
if __name__ == "__main__":

    create_table()

    app.run(debug=True)
