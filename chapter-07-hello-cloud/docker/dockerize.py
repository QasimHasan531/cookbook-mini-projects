"""Recipe: Dockerizing a Python application. The application to put in a container."""
from flask import Flask

app = Flask(__name__)


@app.route("/")
def hello():
    return "Hello World!"


if __name__ == "__main__":
    # 0.0.0.0 makes the app reachable from outside the container
    app.run(host="0.0.0.0", port=5000)
