
from flask import Flask

# Create Flask application
app = Flask(__name__)

# Home page
@app.route("/")
def home():
    return "Welcome to Student Management System!"

# Run application
if __name__ == "__main__":
    app.run(debug=True)
