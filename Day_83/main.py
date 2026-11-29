
from flask import Flask

# Create Flask application
app = Flask(__name__)


# Home route
@app.route("/")
def home():
    return "Welcome to Python Flask!"


# About route
@app.route("/about")
def about():
    return "This is my first Flask application."


# Student route
@app.route("/student")
def student():
    return "Student Name: Lalitendra"


# Contact route
@app.route("/contact")
def contact():
    return "Contact Page"


# Run application
if __name__ == "__main__":
    app.run(debug=True)
