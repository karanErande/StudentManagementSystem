
# Student Management System

A beginner-friendly web application built using Python Flask, MySQL, HTML, CSS, and JavaScript.

## Features

- Add new students
- View all students
- Search students by name and email
- Update student details
- Delete student records
- Frontend form validation
- Backend form validation
- Duplicate email validation
- MySQL database integration
- Responsive CSS design

## Technologies Used

- Python
- Flask
- MySQL
- HTML5
- CSS3
- JavaScript
- mysql-connector-python

## Project Structure

StudentManagementSystem/
│
├── app.py
├── .env
├── .gitignore
├── requirements.txt
│
├── static/
│   └── style.css
│
└── templates/
    ├── index.html
    ├── students.html
    └── edit_student.html

## Database Setup

Create the database:

```sql
CREATE DATABASE student_management;

USE student_management;

CREATE TABLE students (
    student_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL,
    age INT,
    course VARCHAR(100)
);
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/karanErande/StudentManagementSystem.git
```

2. Open project folder:

```bash
cd StudentManagementSystem
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Configure your `.env` file:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=student_management
```

5. Run the application:

```bash
python app.py
```

6. Open browser:

```text
http://127.0.0.1:5000
```

## Author

Student Management System Project
