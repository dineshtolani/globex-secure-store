from flask import Flask, jsonify, render_template  # Add render_template here
from prometheus_client import start_http_server, Counter, Histogram
import os
import time
app = Flask(__name__)

# --- OBSERVABILITY METRICS ---
REQUEST_COUNT = Counter('globex_requests_total', 'Total HTTP Requests', ['method', 'endpoint', 'http_status'])
LATENCY = Histogram('globex_request_latency_seconds', 'Time spent processing request')

@app.route('/')
@LATENCY.time()
def index():
    REQUEST_COUNT.labels('GET', '/', 200).inc()
    return render_template('index.html')

# --- HEALTH PROBES ---
@app.route('/healthz')
def healthz():
    return jsonify(status="UP"), 200

@app.route('/readyz')
def readyz():
    # In a real app, check DB connection here
    return jsonify(status="READY"), 200

if __name__ == '__main__':
    # Start Prometheus metrics server on port 9090
    start_http_server(9090)
    # App runs on 8080
    app.run(host='0.0.0.0', port=8080)
