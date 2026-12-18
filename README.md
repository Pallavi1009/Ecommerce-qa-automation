# E-Commerce QA Automation Framework

## Project Overview

This project is an E-Commerce QA Automation Framework developed using Python, Playwright, and Pytest.

The framework automates functional testing of an e-commerce website, covering UI testing, API testing, and end-to-end testing scenarios.

The project follows the Page Object Model (POM) design pattern to improve code reusability, maintainability, and readability.

**Application Under Test:** [Automation Exercise](https://automationexercise.com/)

## Technologies Used

- **Python** – Programming language
- **Playwright** – Browser automation
- **Pytest** – Test execution framework
- **Pytest-HTML** – HTML test reporting
- **Git & GitHub** – Version control and source code management
- **GitHub Actions** – Continuous Integration (planned)

## Project Structure

```text
ecommerce-qa-automation/
│
├── pages/                  # Page Object Model classes
│
├── tests/
│   ├── ui/                 # UI automation tests
│   ├── api/                # API automation tests
│   └── e2e/                # End-to-end test scenarios
│
├── utilities/              # Reusable utilities
│   ├── logger.py           # Logging configuration
│   └── test_data.py        # Test data generation
│
├── screenshots/            # Failure screenshots
├── reports/                # HTML test reports
├── logs/                   # Execution logs
│
├── conftest.py             # Pytest fixtures and hooks
├── pytest.ini              # Pytest configuration
├── requirements.txt        # Project dependencies
├── .gitignore
└── README.md
```

## Features Implemented

- Automated UI testing using Playwright.
- Login and registration test scenarios.
- Product search and product details validation.
- Add-to-cart functionality testing.
- Cart validation.
- API testing.
- Page Object Model implementation.
- Reusable test data generation.
- Centralized logging.
- Automatic screenshots on test failures.
- HTML test reporting.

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

## Test Reports

The framework uses Pytest-HTML to generate execution reports.

After running the tests, the report is generated at:

```text
reports/test_report.html
```

Open this file in a browser to view the test execution results.

## Logging and Screenshots

- Execution logs are stored in `logs/test_execution.log`.
- Screenshots are automatically captured when a test fails and stored in the `screenshots/` directory.

## Future Enhancements

- GitHub Actions integration for automated test execution.
- Docker integration.
- Expanded API and end-to-end test coverage.
- Improved test data management.
- Enhanced reporting and test execution capabilities.