
from flask import Flask, render_template, request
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


# Add student feature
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

    return "Student added successfully! Go back to home page to add another student."


# View all students feature
@app.route("/students")
def view_students():

    connection = get_db_connection()

    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("students.html", students=students)


# Run application
if __name__ == "__main__":
    app.run(debug=True)
