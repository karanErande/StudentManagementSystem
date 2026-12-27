
from flask import Flask, render_template, request, redirect, url_for
import mysql.connector
from dotenv import load_dotenv
import os
import re

load_dotenv()

app = Flask(__name__)


def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )


@app.route("/")
def home():
    return render_template("index.html")


# Add Student with Backend Validation
@app.route("/add_student", methods=["POST"])
def add_student():

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip().lower()
    age = request.form.get("age", "").strip()
    course = request.form.get("course", "").strip()

    # 1. Name validation
    if len(name) < 2:
        return render_template(
            "index.html",
            error="Name must contain at least 2 characters."
        )

    # 2. Email validation
    email_pattern = r"^[\w.+-]+@[\w-]+\.[\w.-]+$"

    if not re.fullmatch(email_pattern, email):
        return render_template(
            "index.html",
            error="Please enter a valid email address."
        )

    # 3. Age validation
    if age:
        if not age.isdigit():
            return render_template(
                "index.html",
                error="Age must be a valid number."
            )

        age = int(age)

        if age < 1 or age > 100:
            return render_template(
                "index.html",
                error="Age must be between 1 and 100."
            )
    else:
        age = None

    # 4. Database validation
    connection = get_db_connection()
    cursor = connection.cursor()

    # Check duplicate email
    cursor.execute(
        "SELECT * FROM students WHERE email = %s",
        (email,)
    )

    existing_student = cursor.fetchone()

    if existing_student:
        cursor.close()
        connection.close()

        return render_template(
            "index.html",
            error="This email is already registered."
        )

    # 5. Insert student
    query = """
    INSERT INTO students (name, email, age, course)
    VALUES (%s, %s, %s, %s)
    """

    cursor.execute(
        query,
        (name, email, age, course or None)
    )

    connection.commit()

    cursor.close()
    connection.close()

    return redirect(url_for("view_students"))


# View All Students
@app.route("/students")
def view_students():

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        "students.html",
        students=students,
        keyword=""
    )


# Search Student
@app.route("/search")
def search_student():

    keyword = request.args.get("keyword", "").strip()

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
    SELECT * FROM students
    WHERE name LIKE %s OR email LIKE %s
    """

    search_value = "%" + keyword + "%"

    cursor.execute(query, (search_value, search_value))
    students = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        "students.html",
        students=students,
        keyword=keyword
    )


# Edit Student
@app.route("/edit_student/<int:student_id>", methods=["GET", "POST"])
def edit_student(student_id):

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        age = request.form["age"]
        course = request.form["course"]

        query = """
        UPDATE students
        SET name=%s, email=%s, age=%s, course=%s
        WHERE student_id=%s
        """

        cursor.execute(
            query,
            (name, email, age or None, course or None, student_id)
        )

        connection.commit()

        cursor.close()
        connection.close()

        return redirect(url_for("view_students"))

    cursor.execute(
        "SELECT * FROM students WHERE student_id=%s",
        (student_id,)
    )

    student = cursor.fetchone()

    cursor.close()
    connection.close()

    if student is None:
        return "Student not found!", 404

    return render_template("edit_student.html", student=student)


# Delete Student
@app.route("/delete_student/<int:student_id>", methods=["POST"])
def delete_student(student_id):

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM students WHERE student_id=%s",
        (student_id,)
    )

    connection.commit()

    cursor.close()
    connection.close()

    return redirect(url_for("view_students"))


if __name__ == "__main__":
    app.run(debug=True)
