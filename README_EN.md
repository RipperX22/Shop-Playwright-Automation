Shop - Playwright E-commerce Test Automation

A Python-based web UI test automation project for an e-commerce application.

This project uses Playwright and Pytest to automate testing of essential shopping application features. GitHub Actions is integrated to execute automated tests in a Continuous Integration (CI) environment.

Project Overview
Project Name: Shop Playwright Automation
Purpose: Automated UI testing and regression testing for an e-commerce application
Language: Python 3.13
Test Framework: Pytest
Browser Automation: Playwright
CI: GitHub Actions
Tech Stack
Technology	Purpose
Python	Test scripting
Playwright	Browser automation
Pytest	Test execution and management
pytest-html	HTML test reports
Git / GitHub	Version control
GitHub Actions	Continuous Integration
Automated Test Coverage

A total of 10 test cases were created.

Inventory Tests
Verify product list display
Verify product prices
Add products to the shopping cart
Remove products from the shopping cart
Sort products by name in ascending order
Sort products by price in ascending order
Login Tests
Verify login page display
Verify successful login
Verify login failure with invalid credentials
Screenshot Test
Verify screenshot capture functionality when a test fails
Project Structure
text
Shop/
│
├── .github/
│   └── workflows/
│       └── pytest.yml
│
├── pages/
├── tests/
│   ├── test_inventory.py
│   ├── test_login.py
│   └── test_screenshot_capture.py
│
├── test_data/
├── utils/
├── conftest.py
├── requirements.txt
├── .gitignore
└── README.md

How to Run Tests
1. Clone the repository
bash
git clone https://github.com/RipperX22/Shop-Playwright-Automation.git
cd Shop-Playwright-Automation

2. Create and activate a virtual environment
bash
python -m venv .venv


Windows:

powershell
.venv\Scripts\Activate.ps1

3. Install dependencies
bash
pip install -r requirements.txt

4. Install Playwright Chromium
bash
python -m playwright install chromium

5. Run tests
bash
pytest -v

GitHub Actions CI

GitHub Actions is configured to automatically execute tests on the following events:

Push to the main branch
Pull requests targeting the main branch
CI Workflow
Check out the repository
Set up Python
Install project dependencies
Install Chromium browser
Execute Pytest
Upload HTML test reports
Upload failure screenshot artifacts
Test Results
Total test cases: 10
Local test execution: 9 passed, 1 intentionally failed test
GitHub Actions: Workflow success verified

Note: The screenshot test intentionally expects an incorrect page title to verify screenshot capture functionality when a test fails.

What I Learned
Writing automated web UI tests with Python
Browser automation using Playwright
Understanding Pytest fixtures and test organization
Structuring test code using the Page Object Model (POM)
Capturing screenshots on test failures
Version control using Git and GitHub
Implementing CI automation with GitHub Actions
Repository

https://github.com/RipperX22/Shop-Playwright-Automation