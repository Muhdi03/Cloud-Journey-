# Simple Flask Azure Application

This repository demonstrates a production-ready Flask microservice with Azure deployment capabilities. It showcases practical implementation of cloud infrastructure, CI/CD automation, and backend engineering best practices. The project serves as a template for building maintainable, scalable web services on Azure.

## Core Features

- **Flask Web Application**: A lightweight web service with health monitoring endpoints
- **Azure Infrastructure**: Complete Terraform configuration for Azure deployment
- **CI/CD Pipeline**: GitHub Actions workflow for automated testing and deployment
- **Monitoring**: Application Insights integration and structured logging
- **Testing Framework**: Comprehensive test suite for reliability
- **Security**: Managed identity patterns and secure deployment practices

The project implements production-ready patterns including health checks, structured logging, and automated deployment pipelines while maintaining a clean, modular structure that's easy to extend or modify.

## Project Structure

- `simple_flask_app/` — Flask application with endpoints and health checks
- `terraform/` — Infrastructure as Code for Azure resources
- `.github/` — GitHub Actions workflows for CI/CD
- `tests/` — Test suite for the application
- `.venv/` — Python virtual environment (local development)

## Quick start (local)

1. Create and activate a Python virtual environment:

```powershell
python -m venv .venv
.\\.venv\\Scripts\\Activate
```

2. Install dependencies and start the API:

```powershell
pip install -r simple_flask_app\\requirements.txt
python simple_flask_app\\app.py
```

3. Verify service availability:

```
http://127.0.0.1:5000/
http://127.0.0.1:5000/api/health
```

## Deploy to Azure (summary)

1. Authenticate and prepare Terraform:

```powershell
az login
cd terraform
terraform init
terraform plan -out=tfplan
```

2. Apply the plan:

```powershell
terraform apply tfplan
```

## CI/CD notes

- The GitHub Actions workflow executes linting and tests on PRs and builds an artifact on merge to `main`.
- To enable automated deployment, add the following repository secrets in GitHub:
	- `AZURE_WEBAPP_PUBLISH_PROFILE` (publish profile XML) or configure a service principal with deployment rights
	- `AZURE_WEBAPP_NAME` (from Terraform outputs)

## Contact / next steps

If you want this pushed to GitHub, provide the remote URL or confirm the repository name and visibility and I will prepare the push steps. If you'd like, I can also expand this into a longer portfolio-style document with diagrams and benchmarks.

