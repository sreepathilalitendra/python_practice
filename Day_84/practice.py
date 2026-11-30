
from flask import Flask, render_template_string, request

app = Flask(__name__)


# Challenge 1: Home page
@app.route("/")
def home():

    return render_template_string("""
    <html>
    <head>
        <title>Student Website</title>
    </head>
    <body>
        <h1>Welcome to Student Portal</h1>

        <a href="/about">About</a><br>
        <a href="/register">Register</a><br>
        <a href="/courses">Courses</a>
    </body>
    </html>
    """)


# Challenge 2: About page
@app.route("/about")
def about():

    return """
    <h1>About Us</h1>
    <p>This website is developed using Python Flask.</p>
    <a href="/">Home</a>
    """


# Challenge 3: Dynamic student route
@app.route("/student/<name>")
def student(name):

    return f"<h1>Welcome, {name}!</h1>"


# Challenge 4: Dynamic integer route
@app.route("/square/<int:number>")
def square(number):

    result = number ** 2

    return f"<h1>Square of {number} = {result}</h1>"


# Challenge 5, 6 & 7: Student registration form
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        course = request.form.get("course", "").strip()

        if not name or not email or not course:
            return "All fields are required.", 400

        return render_template_string("""
        <h1>Registration Successful!</h1>

        <h2>Student Details</h2>

        <p>Name: {{ name }}</p>
        <p>Email: {{ email }}</p>
        <p>Course: {{ course }}</p>

        <a href="/">Home</a>
        """, name=name, email=email, course=course)

    return render_template_string("""
    <html>
    <head>
        <title>Student Registration</title>
    </head>
    <body>

        <h1>Student Registration Form</h1>

        <form method="POST">

            <label>Name:</label>
            <input type="text" name="name" required>

            <br><br>

            <label>Email:</label>
            <input type="email" name="email" required>

            <br><br>

            <label>Course:</label>
            <input type="text" name="course" required>

            <br><br>

            <button type="submit">Register</button>

        </form>

    </body>
    </html>
    """)


# Challenge 8: CSS styling
@app.route("/styled")
def styled():

    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Styled Page</title>

        <style>
            body {
                background-color: #eeeeee;
                font-family: Arial;
                text-align: center;
                padding: 40px;
            }

            h1 {
                color: #2563eb;
            }

            p {
                font-size: 18px;
            }
        </style>

    </head>
    <body>

        <h1>Python Flask Website</h1>

        <p>Learning HTML, CSS and Python.</p>

    </body>
    </html>
    """


# Challenge 9: Course selection dropdown
@app.route("/courses", methods=["GET", "POST"])
def courses():

    available_courses = [
        "Python",
        "Java",
        "Web Development",
        "Database Management"
    ]

    if request.method == "POST":

        selected_course = request.form.get("course", "")

        if selected_course not in available_courses:
            return "Invalid course selection.", 400

        return f"<h1>Selected Course: {selected_course}</h1>"

    return render_template_string("""
    <h1>Select Your Course</h1>

    <form method="POST">

        <select name="course">

            <option value="Python">Python</option>
            <option value="Java">Java</option>
            <option value="Web Development">
                Web Development
            </option>
            <option value="Database Management">
                Database Management
            </option>

        </select>

        <button type="submit">Submit</button>

    </form>
    """)


# Challenge 10: Mini Student Registration Website
@app.route("/dashboard")
def dashboard():

    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Student Dashboard</title>

        <style>
            body {
                background-color: #f4f4f4;
                font-family: Arial;
                text-align: center;
                padding: 30px;
            }

            .container {
                background: white;
                padding: 25px;
                border-radius: 10px;
            }

            a {
                display: block;
                margin: 15px;
                color: blue;
            }
        </style>

    </head>
    <body>

        <div class="container">

            <h1>Student Dashboard</h1>

            <p>Welcome to our Student Portal!</p>

            <a href="/">Home Page</a>
            <a href="/about">About Page</a>
            <a href="/register">Student Registration</a>
            <a href="/courses">Course Selection</a>
            <a href="/styled">Styled Page</a>

        </div>

    </body>
    </html>
    """


# Start Flask server
if __name__ == "__main__":
    app.run(debug=True)
