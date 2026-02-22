import os
import sqlite3
import requests
import random
from flask import Flask, render_template, request, redirect, session, url_for
from werkzeug.utils import secure_filename
import config
import smtplib
from email.mime.text import MIMEText
import random

app = Flask(__name__)
app.secret_key = config.SECRET_KEY
app.config["UPLOAD_FOLDER"] = config.UPLOAD_FOLDER

os.makedirs("database", exist_ok=True)
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

# -------------------------
# DATABASE INIT
# -------------------------

def init_db():
    conn = sqlite3.connect(config.DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT,
        role TEXT,
        image TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()

# -------------------------
# FIXED ADMIN
# -------------------------

ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin@123"

# -------------------------
# HELPER
# -------------------------

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in config.ALLOWED_EXTENSIONS

# -------------------------
# ROUTES
# -------------------------

@app.route("/")
def home():
    return redirect("/login")

#-------------------------
# OTP
#-------------------------
@app.route("/send_email_otp", methods=["POST"])
def send_email_otp():

    email = request.form.get("email")

    # Do NOT generate new OTP if one already exists
    if session.get("otp") and session.get("otp_email") == email:
        return "OTP already sent"

    otp = str(random.randint(100000, 999999))

    session["otp"] = otp
    session["otp_email"] = email

    print("Generated OTP:", otp)

    # Send email code here...

    # Create email
    msg = MIMEText(f"Your Platform A OTP is: {otp}")
    msg["Subject"] = "Platform A Email Verification OTP"
    msg["From"] = config.EMAIL_ADDRESS
    msg["To"] = email

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(config.EMAIL_ADDRESS, config.EMAIL_PASSWORD)
        server.sendmail(config.EMAIL_ADDRESS, email, msg.as_string())
        server.quit()

        return "OTP Sent Successfully"

    except Exception as e:
        print("Email Error:", e)
        return "Failed to send OTP"
# REGISTER
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        # ALWAYS define file first
        file = request.files.get("image")

        filename = "default.png"

        if file and file.filename != "" and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            file.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))

        conn = sqlite3.connect(config.DATABASE)
        cursor = conn.cursor()

        try:
            cursor.execute(
                "INSERT INTO users (username, password, role, image) VALUES (?, ?, ?, ?)",
                (username, password, "user", filename)
            )
            conn.commit()
        except:
            return "Username already exists"

        conn.close()

        return redirect("/login")

    return render_template("register.html")

# LOGIN
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]
        role = request.form["role"]

        # ADMIN LOGIN
        if role == "admin":
            if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
                session["user"] = username
                session["role"] = "admin"
                return redirect("/admin")
            else:
                return "Invalid Admin Credentials"

        # USER LOGIN
        conn = sqlite3.connect(config.DATABASE)
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        )

        user = cursor.fetchone()
        conn.close()

        if user:
            session["user"] = username
            session["role"] = "user"
            session["image"] = user[4]
            return redirect("/feed")
        else:
            return "Invalid User Credentials"

    return render_template("login.html")

# FEED
@app.route("/feed")
def feed():

    if "user" not in session:
        return redirect("/login")

    return render_template("feed.html", image=session.get("image"))

# ADMIN
@app.route("/admin")
def admin():

    if "role" not in session or session["role"] != "admin":
        return redirect("/login")

    return render_template("admin.html")

# LOGOUT
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

if __name__ == "__main__":
    app.run(debug=True)