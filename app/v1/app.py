from flask import Flask, Response
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

APP_VERSION = "v1"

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
    html_content = f"""
    <html>
        <head>
            <title>Home</title>
            <style>
                body {{
                    background-color: green;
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
            Hello from Stable Version {APP_VERSION}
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
    app.run(host="0.0.0.0", port=5000)