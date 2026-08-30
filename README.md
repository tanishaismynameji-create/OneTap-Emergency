# 🚑 OneTap Emergency

OneTap Emergency is a web-based emergency response system developed using Python, Flask, MySQL, HTML, CSS, and JavaScript.

## Features

- User registration and login
- Emergency SOS button
- Automatic GPS location capture
- Emergency request storage in MySQL
- Email alerts to emergency contacts
- Responder dashboard
- Emergency location displayed on a map
- Accept emergency requests
- Resolve emergency requests
- Emergency status tracking
- Secure environment-variable based email configuration

## Technologies Used

- Python
- Flask
- MySQL
- HTML5
- CSS3
- JavaScript
- Gmail SMTP
- Leaflet Maps

## Project Structure

```text
OneTap-Emergency/
│
├── app.py
├── database.py
├── requirements.txt
├── .env
├── .gitignore
│
├── templates/
│   ├── index.html
│   ├── register.html
│   ├── login.html
│   ├── dashboard.html
│   ├── contacts.html
│   ├── responder.html
│   └── status.html
│
└── static/
    ├── style.css
    └── script.js
    ## Installation

Install the required Python packages:

```bash
pip install -r requirements.txt
## Run the Project

```bash
python app.py
## How It Works

1. User logs into the system.
2. User presses the SOS button.
3. The application captures the user's GPS location.
4. The emergency is stored in MySQL.
5. Emergency contacts receive an email alert.
6. A responder views the emergency.
7. The responder accepts the emergency.
8. The responder resolves the emergency.
9. The user can view the emergency status.
## Security

Sensitive credentials such as email App Passwords are stored in the `.env` file and excluded from Git using `.gitignore`.
## Project Purpose

The purpose of OneTap Emergency is to provide a simple emergency-response system that connects users, emergency contacts, and responders through a centralized web application.