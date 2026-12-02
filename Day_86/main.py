
import sqlite3
import hashlib
import secrets
import hmac

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash
)

app = Flask(__name__)

# Development key only.
# Use a secure environment variable in real applications.
app.secret_key = secrets.token_hex(32)

DATABASE = "users.db"


# Database connection
def get_connection():

    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row

    return connection


# Create users table
def create_table():

    with get_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                salt BLOB NOT NULL,
                password_hash BLOB NOT NULL
            )
        """)


# Password hashing
def hash_password(password):

    salt = secrets.token_bytes(16)

    password_hash = hashlib.scrypt(
        password.encode("utf-8"),
        salt=salt,
        n=2**14,
        r=8,
        p=1,
        dklen=32
    )

    return salt, password_hash


# Password verification
def verify_password(password, salt, stored_hash):

    new_hash = hashlib.scrypt(
        password.encode("utf-8"),
        salt=salt,
        n=2**14,
        r=8,
        p=1,
        dklen=32
    )

    return hmac.compare_digest(
        new_hash,
        stored_hash
    )


# Home page
@app.route("/")
def home():

    return """
    <h1>Python Authentication System</h1>
    <a href="/register">Register</a><br>
    <a href="/login">Login</a>
    """


# Registration
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form.get(
            "username", ""
        ).strip()

        password = request.form.get(
            "password", ""
        )

        if not username or len(password) < 8:
            flash("Enter a username and password of at least 8 characters.")
            return redirect(url_for("register"))

        salt, password_hash = hash_password(password)

        try:

            with get_connection() as connection:

                connection.execute("""
                    INSERT INTO users
                    (username, salt, password_hash)
                    VALUES (?, ?, ?)
                """, (username, salt, password_hash))

            flash("Registration successful!")
            return redirect(url_for("login"))

        except sqlite3.IntegrityError:

            flash("Username already exists.")

    return render_template("register.html")


# Login
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form.get(
            "username", ""
        ).strip()

        password = request.form.get(
            "password", ""
        )

        with get_connection() as connection:

            user = connection.execute("""
                SELECT * FROM users
                WHERE username = ?
            """, (username,)).fetchone()

        if user and verify_password(
            password,
            user["salt"],
            user["password_hash"]
        ):

            session.clear()
            session["user_id"] = user["id"]
            session["username"] = user["username"]

            return redirect(url_for("dashboard"))

        flash("Invalid username or password.")

    return render_template("login.html")


# Protected dashboard
@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect(url_for("login"))

    return render_template(
        "dashboard.html",
        username=session["username"]
    )


# Logout
@app.route("/logout", methods=["POST"])
def logout():

    session.clear()

    return redirect(url_for("login"))


if __name__ == "__main__":

    create_table()

    app.run(debug=True)
