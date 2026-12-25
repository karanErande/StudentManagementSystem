
from flask import Flask, render_template, request
import mysql.connector
from dotenv import load_dotenv
import os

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

    return "Student added successfully!"


if __name__ == "__main__":
    app.run(debug=True)

