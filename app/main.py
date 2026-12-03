
from flask import Flask, request, jsonify
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
import logging
import time

app = Flask(__name__)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)
logger = logging.getLogger(__name__)

todos = []
next_id = 1

# Prometheus metrics
REQUEST_COUNT = Counter(
    "http_requests_total",
    "Total HTTP requests",
    ["method", "endpoint", "status"]
)

REQUEST_LATENCY = Histogram(
    "http_request_duration_seconds",
    "HTTP request duration in seconds",
    ["endpoint"]
)


@app.before_request
def start_timer():
    request.start_time = time.time()


@app.after_request
def record_request(response):
    duration = time.time() - request.start_time
    endpoint = request.endpoint or "unknown"

    REQUEST_COUNT.labels(
        method=request.method,
        endpoint=endpoint,
        status=response.status_code
    ).inc()

    REQUEST_LATENCY.labels(endpoint=endpoint).observe(duration)

    logger.info(
        "request_completed method=%s path=%s status=%s duration=%.4f",
        request.method,
        request.path,
        response.status_code,
        duration
    )

    return response


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": "ESOF401 Todo API"
    }), 200


@app.route("/todos", methods=["GET"])
def get_todos():
    return jsonify(todos), 200


@app.route("/todos", methods=["POST"])
def create_todo():
    global next_id

    data = request.get_json(silent=True)

    if not data or not isinstance(data.get("title"), str) or not data["title"].strip():
        logger.warning("invalid_todo_request")
        return jsonify({"error": "A non-empty title is required"}), 400

    todo = {
        "id": next_id,
        "title": data["title"].strip(),
        "completed": False
    }

    todos.append(todo)
    next_id += 1

    logger.info("todo_created id=%s", todo["id"])

    return jsonify(todo), 201


@app.route("/slow")
def slow():
    time.sleep(2)
    return jsonify({"message": "Slow response completed"}), 200


@app.route("/fail")
def fail():
    logger.error("intentional_test_error")
    return jsonify({"error": "Intentional test failure"}), 500


@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {
        "Content-Type": CONTENT_TYPE_LATEST
    }


if __name__ == "__main__":
   app.run(host="0.0.0.0", port=5001)
