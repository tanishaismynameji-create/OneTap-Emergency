from flask import Flask, render_template, request, redirect, url_for, session
import os
import smtplib
from email.message import EmailMessage
def send_emergency_email(contact_email, contact_name, latitude, longitude):

    sender_email = os.getenv("EMAIL_SENDER")
    app_password = os.getenv("EMAIL_APP_PASSWORD")

    message = EmailMessage()

    message["Subject"] = "🚨 OneTap Emergency Alert"
    message["From"] = sender_email
    message["To"] = contact_email

    message.set_content(
        f"""Emergency Alert from OneTap Emergency

Hello {contact_name},

An emergency SOS has been triggered.

Location:
Latitude: {latitude}
Longitude: {longitude}

Please check on the person immediately.

This is an automated message from the OneTap Emergency system.
"""
    )

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(sender_email, app_password)
        server.send_message(message)
from database import get_db_connection
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

app.secret_key = "onetap-emergency-secret-key"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":
        name = request.form["name"]
        phone = request.form["phone"]
        email = request.form["email"]
        password = request.form["password"]

        password_hash = generate_password_hash(password)

        db = get_db_connection()
        cursor = db.cursor()

        try:
            cursor.execute(
                """
                INSERT INTO users (name, email, phone, password)
                VALUES (%s, %s, %s, %s)
                """,
                (name, email, phone, password_hash)
            )

            db.commit()

        except Exception as e:
            db.rollback()
            cursor.close()
            db.close()

            return f"Registration failed: {e}"

        cursor.close()
        db.close()

        return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        db = get_db_connection()
        cursor = db.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM users WHERE email = %s",
            (email,)
        )

        user = cursor.fetchone()

        cursor.close()
        db.close()

        if user and check_password_hash(user["password"], password):
            session["user_id"] = user["id"]
            session["user_name"] = user["name"]

            return redirect(url_for("dashboard"))

        return "Invalid email or password"

    return render_template("login.html")


@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect(url_for("login"))

    return render_template(
        "dashboard.html",
        name=session["user_name"]
    )


@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("login"))


@app.route("/sos", methods=["POST"])
def sos():

    if "user_id" not in session:
        return {
            "success": False,
            "message": "Please login first"
        }, 401

    data = request.get_json()

    latitude = data.get("latitude")
    longitude = data.get("longitude")

    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute(
        """
        INSERT INTO emergency_requests
        (user_id, emergency_type, latitude, longitude, status)
        VALUES (%s, %s, %s, %s, %s)
        """,
        (
            session["user_id"],
            "General Emergency",
            latitude,
            longitude,
            "ACTIVE"
        )
    )

    db.commit()

    cursor.execute(
        """
        SELECT name, email
        FROM emergency_contacts
        WHERE user_id = %s
        AND email IS NOT NULL
        AND email != ''
        """,
        (session["user_id"],)
    )

    contacts = cursor.fetchall()

    print("Number of email contacts found:", len(contacts))

    cursor.close()
    db.close()

    for contact in contacts:
        try:
            send_emergency_email(
                contact["email"],
                contact["name"],
                latitude,
                longitude
            )
            print("Email sent successfully")

        except Exception as e:
            print("Email notification failed:", e)

    return {
        "success": True,
        "message": "Emergency request created successfully"
    }

@app.route("/status")
def status():

    if "user_id" not in session:
        return redirect(url_for("login"))

    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute(
        """
        SELECT *
        FROM emergency_requests
        WHERE user_id = %s
        ORDER BY id DESC
        LIMIT 1
        """,
        (session["user_id"],)
    )

    emergency = cursor.fetchone()

    cursor.close()
    db.close()

    return render_template(
        "status.html",
        emergency=emergency
    )

@app.route("/contacts", methods=["GET", "POST"])
def contacts():

    if "user_id" not in session:
        return redirect(url_for("login"))

    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    if request.method == "POST":

        name = request.form["name"]
        phone = request.form["phone"]
        email = request.form["email"]
        relationship = request.form.get("relationship", "")

        cursor.execute(
            """
            INSERT INTO emergency_contacts
            (user_id, name, phone, email, relationship)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                session["user_id"],
                name,
                phone,
                email,
                relationship
            )
        )

        db.commit()

    cursor.execute(
        """
        SELECT *
        FROM emergency_contacts
        WHERE user_id = %s
        ORDER BY id DESC
        """,
        (session["user_id"],)
    )

    contacts_list = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template(
        "contacts.html",
        contacts=contacts_list
    )


@app.route("/responder")
def responder():

    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute(
        """
        SELECT *
        FROM emergency_requests
        WHERE status IN ('ACTIVE', 'ACCEPTED', 'RESOLVED')
        ORDER BY created_at DESC
        """
    )

    emergencies = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template(
        "responder.html",
        emergencies=emergencies
    )


@app.route("/accept-emergency/<int:emergency_id>", methods=["POST"])
def accept_emergency(emergency_id):

    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute(
        """
        UPDATE emergency_requests
        SET status = 'ACCEPTED'
        WHERE id = %s
        """,
        (emergency_id,)
    )

    db.commit()

    cursor.close()
    db.close()

    return redirect(url_for("responder"))

@app.route("/resolve-emergency/<int:emergency_id>", methods=["POST"])
def resolve_emergency(emergency_id):

    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute(
        """
        UPDATE emergency_requests
        SET status = 'RESOLVED'
        WHERE id = %s
        """,
        (emergency_id,)
    )

    db.commit()

    cursor.close()
    db.close()

    return redirect(url_for("responder"))

if __name__ == "__main__":
    app.run(debug=True)
    
