# Chapter 7: Cloud Computing

Mini-project: **Hello Cloud**

> This code has not been run, built or deployed yet. The expected output below
> comes from the cookbook and from reading the code.

## Project objective

Make the same "hello" idea ready for three cloud styles: a hosted web app, a
container and a serverless function.

## Concepts covered

**Cloud computing** delivers computing resources over the internet. Its five
characteristics are on-demand self-service, network access, resource sharing,
quick elasticity and measured service.

| Service model | You get | Example |
|---------------|---------|---------|
| SaaS | ready-to-use software | web email |
| PaaS | a platform to build and run your apps | Google App Engine |
| IaaS | virtual machines, storage, networks | Amazon EC2 |

- **Deployment models:** public, private, community and hybrid cloud.
- **Architecture:** the front end is what the user sees; the back end holds
  servers and storage. A **hypervisor** runs virtual machines.
- **Containers and virtual machines:** containers share the host's kernel and are
  light; each virtual machine runs a whole operating system.
- **Image and container:** an image is like a class, a container like an object
  made from it.
- **Serverless (FaaS):** you upload functions; the provider runs and scales them
  when events arrive.
  - Benefits: no server management, automatic scaling, pay for use.
  - Limits: start-up delay, no stored state, resource limits, harder debugging.

## Cookbook code snippets implemented

| Recipe | Files |
|--------|-------|
| Web app on PythonAnywhere | `pythonanywhere/flask_app.py` |
| Dockerizing a Python application | `docker/dockerize.py`, `Dockerfile`, `requirements.txt` |
| AWS Lambda "Hello World" | `serverless/lambda_function.py`, `test_event.json` |

The book shows the Lambda code only as screenshots of an AWS template, so
`lambda_function.py` is written to match that template's purpose.

## Changes from the book

- The Docker file is named `Dockerfile`, not `Dockerfile.py`.
- `python:3.12-alpine` replaces the outdated `python:alpine3.7`.
- Flask debug mode is off: in a container that accepts outside connections it
  would let visitors run code.
- The build command names the image and includes the folder (`.`).
- Use a current Python 3 runtime on Lambda; the book's Python 2.7 is no longer
  offered.

## Project structure

```text
chapter-07-hello-cloud/
├── README.md
├── pythonanywhere/
│   ├── flask_app.py
│   └── requirements.txt
├── docker/
│   ├── Dockerfile
│   ├── dockerize.py
│   └── requirements.txt
└── serverless/
    ├── lambda_function.py
    └── test_event.json
```

## Setup instructions

- **Flask app:** Python 3 and Flask.
- **Docker:** [Docker Desktop](https://docs.docker.com/desktop/).
- **PythonAnywhere:** an account at
  [pythonanywhere.com](https://www.pythonanywhere.com) (the book uses the free
  beginner plan).
- **Lambda:** an [AWS](https://aws.amazon.com) account. AWS can charge money, so
  check the current free tier and pricing first.

Website screens have changed since the book was written.

## How to run the project

### Flask app on your computer (folder `pythonanywhere`)

```powershell
pip install -r requirements.txt
```

```powershell
flask --app flask_app run
```

Then open http://127.0.0.1:5000.

### Deploy to PythonAnywhere

1. Log in and open the **Web** tab.
2. Choose **Add a new web app**, then **Flask**, then a Python 3 version.
3. Replace the generated `flask_app.py` with this project's file.
4. Reload the web app and open `https://<your-username>.pythonanywhere.com`.

### Docker (folder `docker`)

```powershell
docker build --tag my-python-app .
```

```powershell
docker run -p 127.0.0.1:5000:5000 my-python-app
```

Then open http://localhost:5000. To list your images:

```powershell
docker images
```

### Lambda on your computer (folder `serverless`)

```powershell
python lambda_function.py
```

### Deploy to AWS Lambda

1. In the AWS console, open **Lambda** and choose **Create function**.
2. Name it `hello-world-python`, pick a Python 3 runtime and let AWS create a
   basic execution role.
3. Paste in `lambda_function.py` and choose **Deploy**. The handler is
   `lambda_function.lambda_handler`.
4. On the **Test** tab, use the contents of `test_event.json` and run the test.
5. Delete the function when you have finished.

## Expected output

- **Flask app:** the page shows `Hello from Flask!`
- **Docker:** the page shows `Hello World!`
- **Lambda, on your computer:**

```text
value1 = value1
value2 = value2
value3 = value3
Result: value1
```

On AWS, the test succeeds with the result `"value1"`, and the three lines appear
in the log output.
