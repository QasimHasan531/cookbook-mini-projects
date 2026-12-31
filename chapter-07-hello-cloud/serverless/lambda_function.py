"""Recipe: Introducing serverless computing. A "Hello World" AWS Lambda function.

AWS calls lambda_handler() when an event arrives. You can also call it on your
own computer:  python lambda_function.py
"""
import json
import os


def lambda_handler(event, context):
    """`event` is the input data; `context` describes the running function."""
    # print() output goes to the function's log in Amazon CloudWatch
    print("value1 = " + event.get("key1", ""))
    print("value2 = " + event.get("key2", ""))
    print("value3 = " + event.get("key3", ""))
    return event.get("key1", "Hello World")


if __name__ == "__main__":
    folder = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(folder, "test_event.json")) as f:
        test_event = json.load(f)
    print("Result:", lambda_handler(test_event, None))
