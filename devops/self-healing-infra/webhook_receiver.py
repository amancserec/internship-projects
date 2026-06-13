#!/usr/bin/env python3
"""
Self-Healing Infrastructure with Prometheus, Alertmanager & Ansible
DevOps Internship Project

INTRODUCTION:
This project creates an automated self-healing infrastructure that monitors service
health using Prometheus, triggers alerts via Alertmanager, and automatically
recovers failed services using Ansible playbooks.

ABSTRACT:
A complete monitoring and auto-recovery stack that demonstrates modern DevOps
practices. Prometheus monitors service uptime and CPU usage. When thresholds
are breached, Alertmanager sends a webhook to trigger an Ansible playbook that
automatically restarts the failed service.

TOOLS USED:
- Python 3.13
- prometheus_client - metrics exposition
- Flask - webhook receiver
- Docker Compose - service orchestration
- Ansible - automated recovery
- Shell scripting - service management

STEPS INVOLVED:
1. Deploy sample service (HTTP server)
2. Configure Prometheus monitoring rules
3. Set up Alertmanager with webhook receiver
4. Create Ansible playbook for service recovery
5. Test auto-healing by killing the service
6. Verify automatic recovery

CONCLUSION:
This project demonstrates infrastructure automation and self-healing capabilities,
key concepts in modern DevOps and SRE practices.
"""

from flask import Flask, request, jsonify
from prometheus_client import start_http_server, Gauge, Counter, Histogram
import subprocess
import logging
import os
import json
import time
import threading

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# ---- Prometheus Metrics ----
SERVICE_UP = Gauge('service_up', 'Service availability (1=up, 0=down)')
CPU_USAGE = Gauge('cpu_usage_percent', 'Current CPU usage percentage')
MEMORY_USAGE = Gauge('memory_usage_percent', 'Current memory usage percentage')
DISK_USAGE = Gauge('disk_usage_percent', 'Current disk usage percentage')
HTTP_REQUESTS = Counter('http_requests_total', 'Total HTTP requests', ['method', 'endpoint', 'status'])
REQUEST_DURATION = Histogram('request_duration_seconds', 'Request duration in seconds')
RECOVERY_ATTEMPTS = Counter('recovery_attempts_total', 'Total auto-recovery attempts')
RECOVERY_SUCCESS = Counter('recovery_success_total', 'Successful auto-recovery attempts')

# Set initial service status
SERVICE_UP.set(1)


def collect_system_metrics():
    """Collect system metrics and update Prometheus gauges."""
    import psutil
    while True:
        try:
            CPU_USAGE.set(psutil.cpu_percent(interval=1))
            MEMORY_USAGE.set(psutil.virtual_memory().percent)
            DISK_USAGE.set(psutil.disk_usage('/').percent)
        except Exception as e:
            logger.error(f"Error collecting metrics: {e}")
        time.sleep(5)


@app.before_request
def before_request():
    request._start_time = time.time()


@app.after_request
def after_request(response):
    duration = time.time() - getattr(request, '_start_time', time.time())
    REQUEST_DURATION.observe(duration)
    HTTP_REQUESTS.labels(
        method=request.method,
        endpoint=request.endpoint or 'unknown',
        status=response.status_code
    ).inc()
    return response


@app.route('/')
def index():
    return jsonify({
        "service": "Self-Healing Infrastructure",
        "status": "running",
        "endpoints": {
            "/": "Service info",
            "/health": "Health check",
            "/metrics": "Prometheus metrics (via port 8000)",
            "/alert": "Alertmanager webhook endpoint",
            "/status": "Current system status",
            "/simulate/failure": "Simulate a service failure",
            "/simulate/high_cpu": "Simulate high CPU usage",
        }
    })


@app.route('/health')
def health():
    cpu = CPU_USAGE._value.get() if hasattr(CPU_USAGE, '_value') else 0
    return jsonify({
        "status": "healthy",
        "service_up": SERVICE_UP._value.get() if hasattr(SERVICE_UP, '_value') else 1,
        "cpu_percent": cpu,
        "timestamp": time.time()
    })


@app.route('/status')
def status():
    return jsonify({
        "service_up": SERVICE_UP._value.get() if hasattr(SERVICE_UP, '_value') else 1,
        "cpu_percent": CPU_USAGE._value.get() if hasattr(CPU_USAGE, '_value') else 0,
        "memory_percent": MEMORY_USAGE._value.get() if hasattr(MEMORY_USAGE, '_value') else 0,
        "disk_percent": DISK_USAGE._value.get() if hasattr(DISK_USAGE, '_value') else 0,
        "recovery_attempts": RECOVERY_ATTEMPTS._value.get() if hasattr(RECOVERY_ATTEMPTS, '_value') else 0,
    })


@app.route('/alert', methods=['POST'])
def receive_alert():
    """Receive alerts from Alertmanager webhook."""
    alert_data = request.json
    logger.warning(f"Received alert: {json.dumps(alert_data, indent=2)}")

    # Process each alert
    alerts = alert_data.get('alerts', [])
    for alert in alerts:
        labels = alert.get('labels', {})
        alert_name = labels.get('alertname', 'Unknown')
        severity = labels.get('severity', 'warning')

        logger.info(f"Processing alert: {alert_name} (severity: {severity})")

        # Trigger auto-recovery
        if alert_name in ['ServiceDown', 'HighCPU', 'HighMemory']:
            trigger_recovery(alert_name)

    return jsonify({"status": "processed", "alerts_count": len(alerts)})


def trigger_recovery(alert_name):
    """Trigger Ansible playbook for auto-recovery."""
    RECOVERY_ATTEMPTS.inc()
    logger.info(f"Triggering recovery for: {alert_name}")

    try:
        # In a real setup, this would call ansible-playbook
        # For demo, we simulate the recovery
        playbook_path = os.path.join(os.path.dirname(__file__), 'ansible', 'recovery.yml')

        if os.path.exists(playbook_path):
            result = subprocess.run(
                ['ansible-playbook', playbook_path, '-e', f'alert={alert_name}'],
                capture_output=True, text=True, timeout=60
            )
            if result.returncode == 0:
                RECOVERY_SUCCESS.inc()
                logger.info(f"Recovery successful for {alert_name}")
            else:
                logger.error(f"Recovery failed: {result.stderr}")
        else:
            # Simulate recovery for demo
            logger.info(f"Simulating recovery for {alert_name} (playbook not found at {playbook_path})")
            if alert_name == 'ServiceDown':
                SERVICE_UP.set(1)
            time.sleep(2)
            RECOVERY_SUCCESS.inc()

    except Exception as e:
        logger.error(f"Recovery error: {e}")


@app.route('/simulate/failure')
def simulate_failure():
    """Simulate a service failure for testing."""
    SERVICE_UP.set(0)
    logger.warning("Service failure simulated!")
    return jsonify({"status": "failure_simulated", "service_up": 0})


@app.route('/simulate/high_cpu')
def simulate_high_cpu():
    """Simulate high CPU usage for testing."""
    CPU_USAGE.set(95.0)
    logger.warning("High CPU usage simulated!")
    return jsonify({"status": "high_cpu_simulated", "cpu_percent": 95})


def main():
    """Start the webhook receiver and metrics server."""
    # Start Prometheus metrics server on port 8000
    start_http_server(8000)
    logger.info("Prometheus metrics server started on port 8000")

    # Start system metrics collection in background
    try:
        import psutil
        metrics_thread = threading.Thread(target=collect_system_metrics, daemon=True)
        metrics_thread.start()
        logger.info("System metrics collection started")
    except ImportError:
        logger.warning("psutil not available, using simulated metrics")

    # Start Flask webhook receiver
    logger.info("Starting webhook receiver on port 5000")
    app.run(host='0.0.0.0', port=5000, debug=False)


if __name__ == "__main__":
    main()
