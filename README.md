# Advanced Calculator Web Application

## Project Overview

This project is a calculator web application built
with FastAPI, SQLAlchemy, PostgreSQL, and JavaScript.

The application performs mathematical calculations
and stores calculation history in a SQL database.

## New Feature

The original calculator was extended to support:

- Exponentiation
- Modulus
- Advanced input validation
- Error handling for invalid calculations

## Technologies

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- Pydantic
- HTML, CSS, and JavaScript
- Pytest
- Playwright
- Docker
- GitHub Actions

## Installation

Clone the repository:

```bash
git clone https://github.com/franchise22/final-calculator-project.git

cd final-calculator-project
```

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
python -m playwright install chromium
```

## Database Configuration

Create a .env file containing:

```text
DATABASE_URL=postgresql+psycopg://calculator:calculator_dev@localhost:5434/calculator_db
```

Start PostgreSQL:

```bash
docker compose up -d db
```

## Running Locally

```bash
python -m uvicorn app.main:app --reload --port 8001
```

Application: http://localhost:8001

API documentation: http://localhost:8001/docs

## Running Tests

Unit and integration tests:

```bash
python -m pytest tests/test_unit.py tests/test_integration.py -v
```

Code coverage:

```bash
python -m pytest tests/test_unit.py tests/test_integration.py --cov=app
```

With the application running, execute E2E tests:

```bash
TEST_BASE_URL=http://127.0.0.1:8001 python -m pytest tests/test_e2e.py -v
```

## Docker Deployment

```bash
docker compose up --build -d
```

Stop containers:

```bash
docker compose down
```

## Database Migrations

No Alembic migration was required because the
existing calculation model supports the new
operation types without schema modifications.

## CI/CD

GitHub Actions automatically executes unit,
integration, and E2E tests, builds the Docker
image, and publishes the image to Docker Hub
after successful tests on the main branch.

## Docker Hub Repository

https://hub.docker.com/r/knowimstill16/final-calculator-project

## Author

Mike_LouisJeune