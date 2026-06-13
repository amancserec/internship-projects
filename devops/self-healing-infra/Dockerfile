# Dockerfile for Webhook Receiver
FROM python:3.13-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY webhook_receiver.py .
COPY ansible/ /app/ansible/

EXPOSE 5000 8000

CMD ["python", "webhook_receiver.py"]
