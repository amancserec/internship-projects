# CI/CD Pipeline with GitHub Actions & Docker

## Introduction
A complete Continuous Integration and Continuous Deployment (CI/CD) pipeline that automatically builds, tests, and deploys a Docker container. Triggered by GitHub commits with multi-stage Docker builds for optimization.

## Abstract
This project sets up a full CI/CD pipeline using GitHub Actions. On every push to the main branch, the pipeline runs linting (flake8), executes unit tests (pytest), builds a Docker image using multi-stage build, and pushes to Docker Hub. A sample Flask application is included for demonstration.

## Tools Used
- Python 3.13
- Flask - Sample web application
- Docker - Containerization
- GitHub Actions - CI/CD orchestration
- pytest - Unit testing
- flake8 - Linting
- Docker Hub - Image registry

## Steps Involved in Building
1. Created sample Flask application with REST API endpoints
2. Wrote comprehensive unit tests with pytest
3. Created optimized multi-stage Dockerfile
4. Configured GitHub Actions workflow
5. Set up Docker Hub integration
6. Added docker-compose for local development
7. Tested full pipeline end-to-end

## Conclusion
The pipeline automates the entire software delivery process, from code commit to container deployment, demonstrating modern DevOps best practices.

## How to Run Locally
```bash
docker-compose up                 # Start locally
docker build -t myapp .          # Build image
docker run -p 5000:5000 myapp    # Run container
pytest tests/                     # Run tests
```

## Project Structure
```
cicd-pipeline/
├── app.py                # Sample Flask application
├── requirements.txt      # Python dependencies
├── Dockerfile            # Multi-stage Docker build
├── docker-compose.yml    # Local development
├── .github/
│   └── workflows/
│       └── ci.yml        # GitHub Actions pipeline
├── tests/
│   └── test_app.py       # Unit tests
└── README.md            # This file
```
