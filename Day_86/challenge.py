
import os
import hmac
import sqlite3
import hashlib
import secrets

from flask import (
    Flask,
    request,
    redirect,
    url_for,
    session,
    render_template_string
)

app = Flask(__name__)

# Local practice key only.
# Set FLASK_SECRET_KEY in the environment for a stable secret.
app.secret_key = os.environ.get(
    "FLASK_SECRET_KEY",
    "local-development-only-change-this"
)

DATABASE = "challenge_users.db"


# Challenge 1 and 2: Password hashing with a random salt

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


# Challenge 3 and 4: Verify correct and incorrect passwords

def verify_password(password, salt, stored_hash):
    new_hash = hashlib.scrypt(
        password.encode("utf-8"),
        salt=salt,
        n=2**14,
        r=8,
        p=1,
        dklen=32
    )

    return hmac.compare_digest(new_hash, stored_hash)


# Challenge 5: Create SQLite users table

def create_database():
    connection = sqlite3.connect(DATABASE)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            salt BLOB NOT NULL,
            password_hash BLOB NOT NULL
        )
    """)

    connection.commit()
    connection.close()


# Challenge 6 and 7: Register user and prevent duplicates

def register_user(username, password):
    username = username.strip()

    if not username:
        return "Username cannot be empty."

    if len(password) < 8:
        return "Password must contain at least 8 characters."

    salt, password_hash = hash_password(password)

    connection = sqlite3.connect(DATABASE)

    try:
        connection.execute(
            """
            INSERT INTO users (username, salt, password_hash)
            VALUES (?, ?, ?)
            """,
            (username, salt, password_hash)
        )

        connection.commit()
        return "Registration successful!"

    except sqlite3.IntegrityError:
        return "Username already exists."

    finally:
        connection.close()


# Challenge 8: Login function

def login_user(username, password):
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row

    user = connection.execute(
        "SELECT * FROM users WHERE username = ?",
        (username.strip(),)
    ).fetchone()

    connection.close()

    if user is None:
        return None

    if verify_password(
        password,
        user["salt"],
        user["password_hash"]
    ):
        return user["id"]

    return None


# HTML templates

HOME_PAGE = """
<h1>Python Authentication System</h1>
<a href="/register">Register</a>
<br><br>
<a href="/login">Login</a>
"""

REGISTER_PAGE = """
<h1>Register</h1>

<form method="POST">
    <input name="username" placeholder="Username" required>
    <br><br>

    <input
        type="password"
        name="password"
        placeholder="Password"
        required
    >
    <br><br>

    <button type="submit">Register</button>
</form>

<p>{{ message }}</p>
<a href="/login">Already registered? Login</a>
"""

LOGIN_PAGE = """
<h1>Login</h1>

<form method="POST">
    <input name="username" placeholder="Username" required>
    <br><br>

    <input
        type="password"
        name="password"
        placeholder="Password"
        required
    >
    <br><br>

    <button type="submit">Login</button>
</form>

<p>{{ message }}</p>
<a href="/register">Create account</a>
"""

DASHBOARD_PAGE = """
<h1>Welcome, {{ username }}!</h1>
<p>You have successfully logged in.</p>

<form method="POST" action="/logout">
    <button type="submit">Logout</button>
</form>
"""


# Home route

@app.route("/")
def home():
    return render_template_string(HOME_PAGE)


# Challenge 6 and 7: Registration route

@app.route("/register", methods=["GET", "POST"])
def register():
    message = ""

    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        message = register_user(username, password)

    return render_template_string(
        REGISTER_PAGE,
        message=message
    )


# Challenge 8: Login route

@app.route("/login", methods=["GET", "POST"])
def login():
    message = ""

    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        user_id = login_user(username, password)

        if user_id is not None:
            session.clear()
            session["user_id"] = user_id
            session["username"] = username.strip()

            return redirect(url_for("dashboard"))

        message = "Invalid username or password."

    return render_template_string(
        LOGIN_PAGE,
        message=message
    )


# Challenge 9: Protected dashboard

@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect(url_for("login"))

    return render_template_string(
        DASHBOARD_PAGE,
        username=session["username"]
    )


# Challenge 10: Logout

@app.route("/logout", methods=["POST"])
def logout():
    session.clear()

    return redirect(url_for("home"))


if __name__ == "__main__":
    create_database()

    print("Authentication system started!")
    print("Open http://127.0.0.1:5000")

    app.run(debug=True)
