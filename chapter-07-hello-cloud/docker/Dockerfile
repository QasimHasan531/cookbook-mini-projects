# Start from a small image that already has Python
FROM python:3.12-alpine

# Copy this folder into the image and work from there
COPY . /app
WORKDIR /app

# Install the dependencies inside the image
RUN pip install -r requirements.txt

# The port the Flask app listens on
EXPOSE 5000

# What runs when a container starts
CMD ["python", "./dockerize.py"]
