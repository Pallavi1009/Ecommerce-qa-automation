# E-Commerce QA Automation Framework

## Project Overview

An E-Commerce QA Automation Framework developed using Python, Playwright, and Pytest to automate functional testing of an e-commerce application.

The framework covers UI testing, API testing, and end-to-end test scenarios. It follows the **Page Object Model (POM)** design pattern to improve code reusability, maintainability, and readability.

The project also integrates Docker for containerized test execution and GitHub Actions for Continuous Integration (CI/CD).

**Application Under Test:** [Automation Exercise](https://automationexercise.com/)

## Technologies Used

- **Python** – Programming language
- **Playwright** – Browser automation
- **Pytest** – Test execution framework
- **Pytest-HTML** – HTML test reporting
- **Page Object Model (POM)** – Test framework design pattern
- **Git & GitHub** – Version control and source code management
- **Docker** – Containerized test execution
- **Docker Compose** – Simplified container management
- **GitHub Actions** – Continuous Integration (CI/CD)

## Project Structure

```text
ecommerce-qa-automation/
│
├── .github/
│   └── workflows/
│       └── pytest.yml         # GitHub Actions workflow
│
├── pages/                     # Page Object Model classes
│
├── tests/
│   ├── ui/                    # UI automation tests
│   ├── api/                   # API automation tests
│   └── e2e/                   # End-to-end test scenarios
│
├── utilities/                 # Reusable utilities
│   ├── logger.py              # Logging configuration
│   └── test_data.py           # Test data generation
│
├── screenshots/               # Failure screenshots
├── reports/                   # HTML test reports
├── logs/                      # Execution logs
│
├── conftest.py                # Pytest fixtures and hooks
├── pytest.ini                 # Pytest configuration
├── requirements.txt           # Project dependencies
├── Dockerfile                 # Docker image configuration
├── docker-compose.yml         # Docker Compose configuration
├── .dockerignore              # Docker build exclusions
├── .gitignore
└── README.md
```

## Features Implemented

- Automated UI testing using Playwright.
- Login and registration test scenarios.
- Product search and product details validation.
- Add-to-cart functionality testing.
- Cart validation.
- API testing for application endpoints.
- Page Object Model implementation.
- Reusable test data generation.
- Centralized logging.
- Automatic screenshots on test failures.
- HTML test reporting using Pytest-HTML.
- Docker-based test execution.
- Docker Compose for simplified containerized execution.
- GitHub Actions workflow for automated test execution.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/pallavi1009/ecommerce-qa-automation.git
```

### 2. Navigate to the Project Directory

```bash
cd ecommerce-qa-automation
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Install Playwright Browsers

```bash
python -m playwright install
```

## Running Tests

### Run the Complete Test Suite

```bash
python -m pytest
```

### Run UI Tests

```bash
python -m pytest tests/ui -v
```

### Run API Tests

```bash
python -m pytest tests/api -v
```

### Run End-to-End Tests

```bash
python -m pytest tests/e2e -v
```

## Docker Execution

The framework supports containerized test execution using Docker.

### Build the Docker Image

```bash
docker build -t ecommerce-qa-automation .
```

### Run Tests Inside Docker

```bash
docker run --rm ecommerce-qa-automation
```

## Docker Compose

Docker Compose simplifies building the image and running the automation suite.

```bash
docker compose up --build
```

## Continuous Integration (CI/CD)

GitHub Actions is configured to automatically execute the Pytest automation suite when changes are pushed to the `main` branch or when a pull request is created.

The workflow performs the following steps:

1. Checks out the repository.
2. Sets up Python.
3. Installs project dependencies.
4. Installs Playwright browsers.
5. Executes the Pytest automation suite.

## Test Reports

The framework uses Pytest-HTML to generate execution reports.

After running the tests, the report is generated at:

```text
reports/test_report.html
```

Open the report in a browser to review test execution results.

## Logging and Screenshots

- Execution logs are stored in `logs/test_execution.log`.
- Screenshots are automatically captured when a test fails and stored in the `screenshots/` directory.

## Future Enhancements

- Expand API and end-to-end test coverage.
- Improve test data management.
- Enhance reporting and test execution capabilities.

## Repository

[GitHub - E-Commerce QA Automation Framework](https://github.com/pallavi1009/ecommerce-qa-automation)
