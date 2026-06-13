# Multi-stage Dockerfile for CI/CD Pipeline
# Stage 1: Build and test
FROM python:3.13-slim AS builder

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir --user -r requirements.txt

COPY . .

# Run tests during build
RUN python -m pytest tests/ -v --tb=short

# Stage 2: Production image
FROM python:3.13-slim AS production

WORKDIR /app

# Copy only necessary artifacts from builder
COPY --from=builder /root/.local /root/.local
COPY --from=builder /app/app.py .
COPY --from=builder /app/requirements.txt .

# Make sure scripts in .local are usable
ENV PATH=/root/.local/bin:$PATH
ENV PYTHONUNBUFFERED=1

# Create non-root user
RUN groupadd -r appuser && useradd -r -g appuser appuser
USER appuser

EXPOSE 5000

HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')" || exit 1

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "--timeout", "120", "app:app"]
