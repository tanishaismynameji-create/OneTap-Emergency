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

The application was tested for the following major functions:

- User registration and login
- SOS emergency creation
- GPS location capture
- Emergency data storage in MySQL
- Email notification
- Responder dashboard
- Accept emergency functionality
- Resolve emergency functionality
- Emergency status tracking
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