import os
import random
from flask import Flask, Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

APP_VERSION = "v2"

# Failure rate from environment variable
FAILURE_RATE = float(os.getenv("FAILURE_RATE", "0.3"))

# Metrics
REQUEST_COUNTER = Counter(
    "http_requests_total",
    "Total HTTP Requests",
    ["version"]
)

ERROR_COUNTER = Counter(
    "http_errors_total",
    "Total HTTP Errors",
    ["version"]
)


@app.route("/")
def home():
    REQUEST_COUNTER.labels(version=APP_VERSION).inc()

    if random.random() < FAILURE_RATE:
        ERROR_COUNTER.labels(version=APP_VERSION).inc()
        # Show red background even on error
        html_error = """
        <html>
            <head>
                <title>Error</title>
                <style>
                    body {
                        background-color: red;
                        color: white;
                        display: flex;
                        justify-content: center;
                        align-items: center;
                        height: 100vh;
                        margin: 0;
                        font-family: Arial, sans-serif;
                        font-size: 2rem;
                    }
                </style>
            </head>
            <body>
                Internal Server Error
            </body>
        </html>
        """
        return Response(html_error, status=500, mimetype="text/html")

    html_content = f"""
    <html>
        <head>
            <title>Canary</title>
            <style>
                body {{
                    background-color: red;
                    color: white;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    height: 100vh;
                    margin: 0;
                    font-family: Arial, sans-serif;
                    font-size: 2rem;
                }}
            </style>
        </head>
        <body>
            Hello from Canary Version {APP_VERSION}
        </body>
    </html>
    """
    return Response(html_content, mimetype="text/html")


@app.route("/health")
def health():
    return "OK", 200


@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}


if __name__ == "__main__":
    print(f"Starting Canary Version with failure rate {FAILURE_RATE}")
    app.run(host="0.0.0.0", port=5000)