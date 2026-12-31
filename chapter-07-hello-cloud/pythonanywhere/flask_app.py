"""Recipe: Developing web applications with PythonAnywhere.

On PythonAnywhere the service runs `app` for you. To try it on your own
computer:  flask --app flask_app run
"""
from flask import Flask

app = Flask(__name__)


@app.route("/")  # the URL that triggers the function below
def hello_world():
    return "Hello from Flask!"
