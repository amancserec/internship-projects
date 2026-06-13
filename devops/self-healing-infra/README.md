# Self-Healing Infrastructure with Prometheus, Alertmanager & Ansible

## Introduction
An automated self-healing infrastructure stack that monitors service health, triggers automated recovery when failures are detected, and provides real-time visibility into system status.

## Abstract
This project combines Prometheus for monitoring, Alertmanager for alerting, and Ansible for automated recovery. When a service goes down or resource usage exceeds thresholds, an alert is triggered via webhook, which executes an Ansible playbook to automatically restart the service or remediate the issue.

## Tools Used
- Python 3.13
- prometheus_client - Metrics exposition
- Flask - Webhook receiver
- Docker Compose - Service orchestration
- Ansible - Automated recovery
- Prometheus - Monitoring

## Steps Involved in Building
1. Created sample HTTP service to monitor
2. Configured Prometheus scrape targets and Alertmanager rules
3. Built Flask webhook receiver for Alertmanager
4. Created Ansible playbook for service recovery
5. Set up Docker Compose for full stack
6. Added metric simulation endpoints for testing
7. Created visual architecture documentation

## Conclusion
Demonstrates Infrastructure as Code, automated remediation, and observability — core principles of modern DevOps and Site Reliability Engineering.

## How to Run
```bash
docker-compose up -d               # Start full stack
curl http://localhost:5000/status  # Check status
curl http://localhost:5000/simulate/failure  # Test failure recovery
# Access Prometheus at http://localhost:9090
# Access Grafana at http://localhost:3000
```

## Project Structure
```
self-healing-infra/
├── webhook_receiver.py     # Flask webhook + metrics server
├── requirements.txt        # Dependencies
├── Dockerfile             # Container image
├── docker-compose.yml     # Full stack orchestration
├── prometheus/
│   ├── prometheus.yml     # Prometheus config
│   └── alerts.yml        # Alert rules
├── alertmanager/
│   └── alertmanager.yml   # Alertmanager config
├── ansible/
│   └── recovery.yml       # Recovery playbook
└── README.md             # This file
```
