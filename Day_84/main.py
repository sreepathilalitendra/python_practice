
from flask import Flask, render_template, request

app = Flask(__name__)


# Home route
@app.route("/")
def home():

    return render_template("index.html")


# About route
@app.route("/about")
def about():

    return render_template("about.html")


# Dynamic route
@app.route("/student/<name>")
def student(name):

    return f"Welcome, {name}!"


# Registration form
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        course = request.form.get("course", "").strip()
        email = request.form.get("email", "").strip()

        if not name or not course or not email:
            return "All fields are required.", 400

        return render_template(
            "result.html",
            name=name,
            course=course,
            email=email
        )

    return render_template("register.html")


if __name__ == "__main__":
    app.run(debug=True)
