# IS601 Module 13 – JWT Authentication and Playwright E2E Testing

## Project Overview

This project extends Module 12 by implementing JWT-based user registration and login using FastAPI, PostgreSQL, SQLAlchemy, and Pydantic. It also includes front-end registration and login pages with client-side validation and automated Playwright end-to-end testing.

## Features

- User registration and login
- Secure Argon2 password hashing
- JWT token generation and verification
- PostgreSQL database integration
- Pydantic data validation
- HTML, CSS, and JavaScript front-end pages
- Client-side form validation
- Automated Python and Playwright testing
- GitHub Actions CI/CD
- Trivy security scanning
- Automated Docker Hub deployment

## Running the Application

Clone the repository:

```bash
git clone https://github.com/hkasunmu/IS601-Module-13.git
cd IS601-Module-13
```

Create a private `.env` file using `.env.example` as a template. Configure your database password, secure JWT secret key, and pgAdmin credentials.

Start the application using Docker:

```bash
docker compose up --build -d
```

## Front-End Pages

- Registration: http://localhost:8001/register.html
- Login: http://localhost:8001/login.html
- API Documentation: http://localhost:8001/docs

## Running Playwright Tests

With the application running, install the required dependencies and Chromium browser:

```bash
pip install -r requirements.txt
python -m playwright install chromium
python -m pytest tests/test_e2e.py -v
```

## Testing Results

All four Playwright E2E tests passed successfully:

- Successful user registration
- Successful user login
- Registration with a short password
- Login with an incorrect password

## CI/CD Pipeline

GitHub Actions automatically runs Python tests, starts the FastAPI server, executes Playwright tests, builds the Docker image, performs a Trivy security scan, and deploys the image to Docker Hub when all required checks pass.

## Repository Links

GitHub: https://github.com/hkasunmu/IS601-Module-13

Docker Hub: https://hub.docker.com/r/hkasunmu/is601-module13

## Author

Helena Kasunmu

IS601 – Module 13
