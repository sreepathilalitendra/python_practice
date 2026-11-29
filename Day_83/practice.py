
from flask import Flask

app = Flask(__name__)


# Challenge 1 & 2: Home page
@app.route("/")
def home():
    return """
    <h1>Welcome to My Website</h1>
    <p>This is my first Flask application.</p>
    """


# Challenge 3: About page
@app.route("/about")
def about():
    return """
    <h1>About Me</h1>
    <p>My name is Lalitendra.</p>
    <p>I am a Diploma CSE student.</p>
    """


# Challenge 4: Student page
@app.route("/student")
def student():
    return """
    <h1>Student Information</h1>
    <p>Name: Lalitendra</p>
    <p>Course: Diploma CSE</p>
    <p>College: St. Mary's Group of Institutions</p>
    """


# Challenge 5: Course page
@app.route("/course")
def course():
    return """
    <h1>My Courses</h1>
    <ul>
        <li>Python</li>
        <li>Java</li>
        <li>Database Management</li>
        <li>Web Development</li>
    </ul>
    """


# Challenge 6: Contact page
@app.route("/contact")
def contact():
    return """
    <h1>Contact Page</h1>
    <p>Email: student@example.com</p>
    <p>Location: Hyderabad</p>
    """


# Challenge 7: HTML response
@app.route("/html")
def html_page():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Flask HTML Page</title>
    </head>
    <body>
        <h1>Learning Flask</h1>
        <p>Python makes web development easier.</p>
    </body>
    </html>
    """


# Challenge 8: Python learning progress
@app.route("/progress")
def progress():
    return """
    <h1>Python Learning Progress</h1>
    <h2>Day 83 of 100</h2>
    <p>17 days remaining!</p>
    """


# Challenge 9: CodeMonolith introduction
@app.route("/codemonolith")
def codemonolith():
    return """
    <h1>Welcome to CodeMonolith</h1>
    <p>A platform for programming and technology learning.</p>
    <p>Learn. Build. Practice.</p>
    """


# Challenge 10: Mini Student Information Website
@app.route("/dashboard")
def dashboard():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Student Dashboard</title>
    </head>
    <body>
        <h1>Student Dashboard</h1>

        <h2>Personal Details</h2>
        <p>Name: Lalitendra</p>
        <p>Course: Diploma CSE</p>

        <h2>Skills</h2>
        <ul>
            <li>Python</li>
            <li>Java</li>
            <li>SQL</li>
            <li>Flask</li>
        </ul>

        <h2>Learning Goal</h2>
        <p>Become a skilled Python developer.</p>

        <a href="/">Home</a>
        <a href="/about">About</a>
        <a href="/student">Student</a>
        <a href="/course">Courses</a>
        <a href="/contact">Contact</a>
        <a href="/progress">Progress</a>
    </body>
    </html>
    """


# Run Flask application
if __name__ == "__main__":
    app.run(debug=True)
