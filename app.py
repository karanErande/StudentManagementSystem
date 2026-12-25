
from flask import Flask, render_template, request, redirect, url_for
import mysql.connector
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Create Flask application
app = Flask(__name__)


# MySQL connection function
def get_db_connection():
    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )
    return connection


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Add student
@app.route("/add_student", methods=["POST"])
def add_student():

    name = request.form["name"]
    email = request.form["email"]
    age = request.form["age"]
    course = request.form["course"]

    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO students (name, email, age, course)
    VALUES (%s, %s, %s, %s)
    """

    cursor.execute(query, (name, email, age or None, course or None))

    connection.commit()

    cursor.close()
    connection.close()

    return redirect(url_for("view_students"))


# View all students
@app.route("/students")
def view_students():

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("students.html", students=students)


# Edit student page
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
        SET name = %s,
            email = %s,
            age = %s,
            course = %s
        WHERE student_id = %s
        """

        cursor.execute(
            query,
            (name, email, age or None, course or None, student_id)
        )

        connection.commit()

        cursor.close()
        connection.close()

        return redirect(url_for("view_students"))

    # Fetch existing student details
    cursor.execute(
        "SELECT * FROM students WHERE student_id = %s",
        (student_id,)
    )

    student = cursor.fetchone()

    cursor.close()
    connection.close()

    if student is None:
        return "Student not found!", 404

    return render_template("edit_student.html", student=student)


# Run application
if __name__ == "__main__":
    app.run(debug=True)
