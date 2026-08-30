# 🚑 OneTap Emergency
## Project Report
## 1. Introduction

OneTap Emergency is a web-based emergency response system designed to help users quickly send an emergency request along with their current location. The system connects the user with emergency contacts and responders through a centralized application.

## 2. Problem Statement

During an emergency, contacting the right person quickly and communicating the user's exact location can be difficult. Traditional methods may require multiple steps and may delay the response.

OneTap Emergency aims to reduce this delay by providing a simple SOS-based system that captures the user's location, stores the emergency request, notifies emergency contacts, and allows responders to manage the request.

## 3. Objectives

The main objectives of OneTap Emergency are:

- To provide a quick SOS mechanism for emergency situations.
- To capture and share the user's current GPS location.
- To store emergency requests securely in a MySQL database.
- To notify emergency contacts through email.
- To provide responders with a dashboard for managing emergencies.
- To track emergency requests from ACTIVE to ACCEPTED and finally RESOLVED.

## 4. Technologies Used

- Python
- Flask
- MySQL
- HTML5
- CSS3
- JavaScript
- Gmail SMTP
- Leaflet Maps

## 5. System Features

1. User Registration and Login
2. Emergency SOS Button
3. GPS Location Capture
4. Emergency Request Storage
5. Email Notification to Emergency Contacts
6. Responder Dashboard
7. Accept Emergency Request
8. Resolve Emergency Request
9. Emergency Status Tracking
10. MySQL Database Integration

## 6. System Workflow

1. The user registers and logs into the application.
2. The user accesses the emergency dashboard.
3. The user presses the SOS button during an emergency.
4. The browser captures the user's current GPS coordinates.
5. The emergency request is stored in the MySQL database.
6. Emergency contacts are notified through email.
7. The responder views the emergency on the responder dashboard.
8. The responder accepts the emergency.
9. After handling the emergency, the responder marks it as RESOLVED.
10. The user can view the updated emergency status.

## 7. Database Design

The project uses MySQL to store and manage application data.

### Main Data Stored

- User information
- Emergency requests
- Emergency type
- GPS latitude and longitude
- Emergency status

### Emergency Status Values

- ACTIVE — Emergency has been created.
- ACCEPTED — A responder has accepted the emergency.
- RESOLVED — The emergency has been handled and closed.

## 8. System Architecture

The OneTap Emergency system follows a simple web-based architecture:

User Browser
       ↓
Flask Web Application
       ↓
MySQL Database
       ↓
Responder Dashboard

The application uses Flask as the backend, HTML/CSS/JavaScript for the frontend, MySQL for data storage, and email services for emergency notifications.

## 9. Testing

The application was tested to verify that the major modules and functionalities work as expected.

| Test Case | Expected Result | Result |
|---|---|---|
| User Registration | New user account is created successfully | Pass |
| User Login | Registered user can log in successfully | Pass |
| SOS Button | Emergency request is created | Pass |
| GPS Location | Current latitude and longitude are captured | Pass |
| Database Storage | Emergency details are stored in MySQL | Pass |
| Email Notification | Emergency contact receives notification | Pass |
| Responder Dashboard | Active emergencies are displayed | Pass |
| Accept Emergency | Emergency status changes to ACCEPTED | Pass |
| Resolve Emergency | Emergency status changes to RESOLVED | Pass |
| Status Tracking | User can view the current emergency status | Pass |

All major functions were tested during development and the implemented features worked as expected.

## 10. Conclusion

OneTap Emergency successfully demonstrates a web-based emergency response system using Python, Flask, MySQL, HTML, CSS, and JavaScript. The system provides SOS-based emergency reporting, GPS location capture, email notifications, and responder management.

The project demonstrates how different technologies can be integrated to create a practical application for emergency situations.

## 11. Future Enhancements

The system can be further improved by adding:

- Real-time ambulance or responder location tracking.
- SMS and push notifications.
- Integration with hospital and ambulance services.
- Mobile application support.
- Multiple responder roles and permissions.
- Emergency analytics and reporting.

---

# REFERENCES

1. Python Documentation — https://docs.python.org/
2. Flask Documentation — https://flask.palletsprojects.com/
3. MySQL Documentation — https://dev.mysql.com/doc/
4. MDN Web Docs — https://developer.mozilla.org/
5. Leaflet Documentation — https://leafletjs.com/
6. GitHub Documentation — https://docs.github.com/

# 🚑 ONETAP EMERGENCY

## Web-Based Emergency Response System

### PROJECT REPORT

**Submitted in partial fulfillment of the requirements for the award of the degree of**

**Bachelor of Technology in Computer Science and Engineering**

---

### Submitted By

**Name:** Tanisha  
**Roll Number:** ____________________  
**Semester:** 7th Semester  
**Session:** 2026–27

### Under the Guidance of

**Guide Name:** ____________________

---

**Department of Computer Science and Engineering**

**College/Institute Name:** ____________________

**Academic Year: 2026–27**
---

# CERTIFICATE

This is to certify that **Tanisha**, a student of **Bachelor of Technology in Computer Science and Engineering**, has successfully completed the project titled **“OneTap Emergency – Web-Based Emergency Response System”** as part of the academic requirements for the **7th Semester**.

The project has been developed using Python, Flask, MySQL, HTML, CSS, and JavaScript under the guidance of the concerned faculty member.

<br>

**Project Guide:** __________________________

**Signature:** ______________________________

**Date:** __________________________________

**Department:** Computer Science and Engineering
---

# DECLARATION

I hereby declare that the project titled **“OneTap Emergency – Web-Based Emergency Response System”** is my original work carried out as part of the academic requirements for the 7th Semester of the Bachelor of Technology in Computer Science and Engineering.

I further declare that this project has not been submitted previously, in whole or in part, for the award of any other degree or academic qualification.

<br>

**Name:** Tanisha

**Roll Number:** ____________________

**Signature:** ______________________

**Date:** ___________________________
---

# ACKNOWLEDGEMENT

I would like to express my sincere gratitude to my project guide, faculty members, and the Department of Computer Science and Engineering for their valuable guidance and support throughout the development of this project.

I am also thankful to my friends and everyone who provided suggestions, encouragement, and assistance during the implementation and testing of the OneTap Emergency system.

Finally, I would like to thank my institution for providing the resources and learning environment required to complete this project successfully.
---

# ABSTRACT

OneTap Emergency is a web-based emergency response system developed to provide users with a quick and convenient method of reporting emergencies. The system allows a registered user to send an SOS request along with their current GPS location.

The application is developed using Python and Flask for the backend, HTML, CSS, and JavaScript for the frontend, and MySQL for database management. Emergency requests are stored in the database and can be viewed by responders through a dedicated dashboard. The system also supports email notifications to emergency contacts and provides emergency status tracking.

The main purpose of the project is to demonstrate how web technologies, databases, GPS functionality, and communication services can be integrated into a practical emergency-response application.
---

# TABLE OF CONTENTS

---

# PROJECT STRUCTURE

The OneTap Emergency project is organized into separate files and folders to keep the application modular and easy to maintain.

```text
OneTap-Emergency/
│
├── app.py
├── database.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
│
├── static/
│   ├── script.js
│   └── style.css
│
├── templates/
│   ├── index.html
│   ├── register.html
│   ├── login.html
│   ├── dashboard.html
│   ├── responder.html
│   ├── contacts.html
│   └── status.html
│
└── Project_Report/
    ├── Project_Report.md
    └── screenshots/

    ---

# SYSTEM REQUIREMENTS

## Hardware Requirements

- Computer or laptop
- Minimum 4 GB RAM
- Minimum 10 GB available storage
- Internet connection
- GPS-enabled device or browser location support

## Software Requirements

- Windows, Linux, or macOS
- Python 3.x
- Flask
- MySQL Server
- MySQL Workbench
- Visual Studio Code
- Modern web browser such as Google Chrome or Microsoft Edge
- Git and GitHub

---

# SYSTEM MODULES

## 1. User Module

The User Module allows users to register, log in, manage emergency contacts, and send SOS requests during emergency situations.

## 2. Emergency Module

The Emergency Module handles the creation and management of emergency requests. It captures the user's GPS coordinates and stores the emergency information in the MySQL database.

## 3. Notification Module

The Notification Module sends emergency notifications to registered emergency contacts through email.

## 4. Responder Module

The Responder Module provides a dedicated dashboard where responders can view active emergencies, accept requests, and update emergency statuses.

## 5. Database Module

The Database Module manages communication between the Flask application and MySQL. It stores user information, emergency requests, locations, and status updates.

---

# DATABASE SCHEMA

The application uses MySQL to store and manage the data required for the emergency response system.

## Emergency Table

The emergency request table contains information such as:

| Field | Description |
|---|---|
| `id` | Unique identifier for the emergency |
| `user_id` | Identifies the user who created the emergency |
| `emergency_type` | Type of emergency reported |
| `latitude` | User's GPS latitude |
| `longitude` | User's GPS longitude |
| `status` | Current emergency status |

The `status` field is used to track the progress of an emergency from **ACTIVE** to **ACCEPTED** and finally **RESOLVED**.

The database allows the application to store emergency information persistently and retrieve it for users and responders.

---

# IMPLEMENTATION DETAILS

## Frontend

The frontend of OneTap Emergency is developed using HTML, CSS, and JavaScript. The interface provides pages for registration, login, user dashboard, emergency contacts, emergency status, and responder management.

## Backend

The backend is developed using Python and Flask. Flask handles HTTP requests, user authentication, emergency creation, status updates, database operations, and communication with the frontend.

## Database Connectivity

MySQL is used as the relational database. The Flask application connects to MySQL through the database configuration implemented in `database.py`.

## GPS Location

The application uses browser-based location services to obtain the user's latitude and longitude when an SOS request is submitted. This location information is stored along with the emergency request.

## Email Notification

The system uses email services to notify registered emergency contacts when an emergency request is created.

## Responder Management

Responders can access the responder dashboard to view active emergency requests. They can accept an emergency and later mark it as resolved, allowing the system to maintain the current status of each request.

---

# SYSTEM SCREENSHOTS

## Home Page

The home page provides an entry point to the OneTap Emergency application and allows users to access the emergency assistance system.

![OneTap Emergency Home Page](screenshots/Screenshot%202026-08-30%20195026.png)

*Figure 1: OneTap Emergency Home Page*

1. [Introduction](#1-introduction)
2. [Problem Statement](#2-problem-statement)
3. [Objectives](#3-objectives)
4. [Technologies Used](#4-technologies-used)
5. [System Features](#5-system-features)
6. [System Workflow](#6-system-workflow)
7. [Database Design](#7-database-design)
8. [System Architecture](#8-system-architecture)
9. [Testing](#9-testing)
10. [Conclusion](#10-conclusion)
11. [Future Enhancements](#11-future-enhancements)

## Emergency Status

The status page displays the current state of an emergency request so that the user can track its progress.

![Emergency Status - Active](screenshots/Screenshot%202026-08-30%20210154.png)

*Figure 2: Emergency Status - ACTIVE*