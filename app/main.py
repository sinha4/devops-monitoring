from flask import Flask, jsonify, Response
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
import time

app = Flask(__name__)

REQUEST_COUNT = Counter(
    "app_requests_total",
    "Total application requests",
    ["method", "endpoint", "status"]
)

REQUEST_LATENCY = Histogram(
    "app_request_latency_seconds",
    "Application request latency"
)

@app.before_request
def start_timer():
    from flask import request
    request.start_time = time.time()

@app.after_request
def record_metrics(response):
    from flask import request

    if request.path != "/metrics":
        latency = time.time() - request.start_time

        REQUEST_COUNT.labels(
            request.method,
            request.path,
            response.status_code
        ).inc()

        REQUEST_LATENCY.observe(latency)

    return response

@app.route("/")
def home():
    return jsonify({
        "project": "DevOps Monitoring System",
        "application": "Flask API",
        "version": "1.0",
        "status": "running"
    })

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

@app.route("/api")
def api():
    return jsonify({
        "message": "Hello from Kubernetes!",
        "deployment": "successful"
    })

@app.route("/metrics")
def metrics():
    return Response(
        generate_latest(),
        mimetype=CONTENT_TYPE_LATEST
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
