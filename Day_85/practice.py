
import sqlite3

from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

DATABASE = "challenge_students.db"


# Database connection
def get_connection():

    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row

    return connection


# Create database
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


# Common HTML layout
def page(content):

    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Student Management System</title>

        <style>
            body {
                font-family: Arial;
                background: #f1f5f9;
                padding: 25px;
            }

            .container {
                max-width: 900px;
                margin: auto;
                background: white;
                padding: 25px;
                border-radius: 10px;
            }

            h1 {
                color: #2563eb;
            }

            input, select {
                padding: 10px;
                margin: 8px;
            }

            button {
                background: #2563eb;
                color: white;
                padding: 10px;
                border: none;
                cursor: pointer;
            }

            table {
                width: 100%;
                border-collapse: collapse;
            }

            th, td {
                padding: 10px;
                border: 1px solid #ddd;
            }

            th {
                background: #2563eb;
                color: white;
            }

            a {
                margin: 5px;
            }

            .delete {
                background: #dc2626;
            }
        </style>

    </head>
    <body>

        <div class="container">

            {{ content | safe }}

        </div>

    </body>
    </html>
    """, content=content)


# Challenge 1: Add student
@app.route("/add", methods=["GET", "POST"])
def add_student():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        course = request.form.get("course", "").strip()

        try:
            marks = float(request.form.get("marks", ""))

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

            return redirect(url_for("home"))

        except ValueError:
            return "Invalid student details or marks.", 400

        except sqlite3.IntegrityError:
            return "Email already exists.", 409

    return page("""
        <h1>Add Student</h1>

        <form method="POST">

            <input name="name"
                   placeholder="Student Name" required>

            <input type="email" name="email"
                   placeholder="Email" required>

            <select name="course" required>
                <option value="">Select Course</option>
                <option value="Python">Python</option>
                <option value="Java">Java</option>
                <option value="CSE">CSE</option>
                <option value="Web Development">
                    Web Development
                </option>
            </select>

            <input type="number" name="marks"
                   placeholder="Marks"
                   min="0" max="100"
                   step="0.01" required>

            <button type="submit">Add Student</button>

        </form>

        <a href="/">Home</a>
    """)


# Challenge 2: Display all students
@app.route("/")
def home():

    with get_connection() as connection:

        students = connection.execute(
            "SELECT * FROM students ORDER BY id"
        ).fetchall()

    content = """
        <h1>Student Management System</h1>

        <a href="/add">Add Student</a>
        <a href="/search">Search Student</a>
        <a href="/statistics">Statistics</a>

        <table>
            <tr>
                <th>ID</th>
                <th>Name</th>
                <th>Email</th>
                <th>Course</th>
                <th>Marks</th>
                <th>Actions</th>
            </tr>
    """

    for student in students:

        content += f"""
            <tr>
                <td>{student['id']}</td>
                <td>{student['name']}</td>
                <td>{student['email']}</td>
                <td>{student['course']}</td>
                <td>{student['marks']}</td>

                <td>
                    <a href="/edit/{student['id']}">Edit</a>

                    <form method="POST"
                          action="/delete/{student['id']}"
                          style="display:inline">

                        <button class="delete"
                                type="submit">
                            Delete
                        </button>

                    </form>
                </td>
            </tr>
        """

    content += "</table>"

    return page(content)


# Challenge 3: Search students by name
@app.route("/search", methods=["GET", "POST"])
def search_student():

    results = []

    if request.method == "POST":

        name = request.form.get("name", "").strip()

        with get_connection() as connection:

            results = connection.execute("""
                SELECT * FROM students
                WHERE name LIKE ?
            """, (f"%{name}%",)).fetchall()

    content = """
        <h1>Search Student</h1>

        <form method="POST">
            <input name="name"
                   placeholder="Enter student name"
                   required>

            <button type="submit">Search</button>
        </form>
    """

    for student in results:

        content += f"""
            <p>
                {student['name']} -
                {student['course']} -
                {student['marks']} marks
            </p>
        """

    content += '<a href="/">Home</a>'

    return page(content)


# Challenge 4: Update student marks
@app.route("/edit/<int:student_id>", methods=["GET", "POST"])
def edit_student(student_id):

    with get_connection() as connection:

        student = connection.execute(
            "SELECT * FROM students WHERE id = ?",
            (student_id,)
        ).fetchone()

        if student is None:
            return "Student not found.", 404

        if request.method == "POST":

            try:
                marks = float(
                    request.form.get("marks", "")
                )

                if not 0 <= marks <= 100:
                    raise ValueError

                connection.execute("""
                    UPDATE students
                    SET marks = ?
                    WHERE id = ?
                """, (marks, student_id))

                return redirect(url_for("home"))

            except ValueError:
                return "Enter marks between 0 and 100.", 400

    return page(f"""
        <h1>Update Student Marks</h1>

        <p>Student: {student['name']}</p>

        <form method="POST">
            <input type="number" name="marks"
                   min="0" max="100" step="0.01"
                   value="{student['marks']}"
                   required>

            <button type="submit">Update</button>
        </form>

        <a href="/">Home</a>
    """)


# Challenge 5: Delete student
@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):

    with get_connection() as connection:

        connection.execute(
            "DELETE FROM students WHERE id = ?",
            (student_id,)
        )

    return redirect(url_for("home"))


# Challenge 6: Total student count
@app.route("/count")
def student_count():

    with get_connection() as connection:

        count = connection.execute(
            "SELECT COUNT(*) FROM students"
        ).fetchone()[0]

    return page(f"""
        <h1>Total Students</h1>
        <h2>{count}</h2>
        <a href="/">Home</a>
    """)


# Challenge 7: Students scoring above 75
@app.route("/top-students")
def top_students():

    with get_connection() as connection:

        students = connection.execute("""
            SELECT * FROM students
            WHERE marks > 75
            ORDER BY marks DESC
        """).fetchall()

    content = "<h1>Students Scoring Above 75</h1>"

    for student in students:

        content += f"""
            <p>
                {student['name']} -
                {student['marks']} marks
            </p>
        """

    content += '<a href="/">Home</a>'

    return page(content)


# Challenge 8: Course dropdown
@app.route("/course-search", methods=["GET", "POST"])
def course_search():

    selected_course = ""
    students = []

    if request.method == "POST":

        selected_course = request.form.get("course", "")

        allowed_courses = [
            "Python",
            "Java",
            "CSE",
            "Web Development"
        ]

        if selected_course not in allowed_courses:
            return "Invalid course.", 400

        with get_connection() as connection:

            students = connection.execute("""
                SELECT * FROM students
                WHERE course = ?
            """, (selected_course,)).fetchall()

    content = """
        <h1>Search by Course</h1>

        <form method="POST">

            <select name="course" required>
                <option value="Python">Python</option>
                <option value="Java">Java</option>
                <option value="CSE">CSE</option>
                <option value="Web Development">
                    Web Development
                </option>
            </select>

            <button type="submit">Search</button>

        </form>
    """

    for student in students:

        content += f"""
            <p>{student['name']} - {student['course']}</p>
        """

    content += '<a href="/">Home</a>'

    return page(content)


# Challenge 9: Student statistics
@app.route("/statistics")
def statistics():

    with get_connection() as connection:

        total = connection.execute(
            "SELECT COUNT(*) FROM students"
        ).fetchone()[0]

        average = connection.execute(
            "SELECT AVG(marks) FROM students"
        ).fetchone()[0]

        highest = connection.execute(
            "SELECT MAX(marks) FROM students"
        ).fetchone()[0]

        lowest = connection.execute(
            "SELECT MIN(marks) FROM students"
        ).fetchone()[0]

    return page(f"""
        <h1>Student Statistics</h1>

        <p>Total Students: {total}</p>
        <p>Average Marks: {average or 0:.2f}</p>
        <p>Highest Marks: {highest or 0}</p>
        <p>Lowest Marks: {lowest or 0}</p>

        <a href="/">Home</a>
    """)


# Challenge 10: Complete student management system
@app.route("/dashboard")
def dashboard():

    return page("""
        <h1>Student Management Dashboard</h1>

        <p>Manage your student records.</p>

        <a href="/">View Students</a><br><br>
        <a href="/add">Add Student</a><br><br>
        <a href="/search">Search Student</a><br><br>
        <a href="/count">Total Students</a><br><br>
        <a href="/top-students">Top Students</a><br><br>
        <a href="/course-search">Search by Course</a><br><br>
        <a href="/statistics">Student Statistics</a>
    """)


# Start application
if __name__ == "__main__":

    create_table()

    app.run(debug=True)
