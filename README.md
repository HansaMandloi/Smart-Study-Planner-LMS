# Smart Study Planner LMS

A web-based Learning Management System (LMS) built using Flask, MySQL, HTML, CSS, and Bootstrap.

## Features

* User Registration
* User Login & Logout
* Session Management
* Dashboard
* Add Courses
* View Courses
* Edit Courses
* Delete Courses
* MySQL Database Integration
* Responsive Bootstrap UI

## Technologies Used

### Backend

* Python
* Flask
* MySQL
* MySQL Connector

### Frontend

* HTML5
* CSS3
* Bootstrap 5

### Database

* MySQL

## Project Structure

```text
Smart-Study-Planner-LMS/
│
├── app.py
├── requirements.txt
├── README.md
│
├── static/
│   └── style.css
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── courses.html
│   ├── add_course.html
│   └── edit_course.html
│
└── .gitignore
```

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd Smart-Study-Planner-LMS
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure MySQL

Create a database:

```sql
CREATE DATABASE studyplanner;
```

Update database credentials in `app.py`.

### Run Project

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

## Future Enhancements

* Task Management System
* Study Planner Calendar
* Progress Tracking
* Notifications & Reminders
* Course Search
* User Profile Management

## Author

Hansa Mandloi

## License

This project is developed for educational and learning purposes.
