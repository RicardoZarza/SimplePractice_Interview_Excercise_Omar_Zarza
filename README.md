# Simple Practice — Interview Automation  
## Exercise

This project was developed as part of a technical interview and contains an automated test suite for the Simple Practice test environment.

The automation validates a full end-to-end workflow using:
- Python  
- Selenium WebDriver  
- Pytest  
- Page Object Model (POM)

The goal is to ensure that the login functionality and task management features behave correctly in the test environment.

---

## Automated User Story

As a user of the Simple Practice test environment  
I want to log in with valid credentials  
So that I can access the Tasks page, create a new task, verify that it was created, mark it as completed, and confirm that its status updates correctly.

---

## Automated Flow

The automation performs the following steps:

1. Navigates to the login page of the test environment.  
2. Logs in using valid credentials.  
3. Confirms that the login is successful.  
4. Navigates to the Tasks section.  
5. Creates a new task.  
6. Verifies that the task appears in the list.  
7. Marks the task as completed.  
8. Validates that the task status updates to Completed.

---

## Project Architecture

The project follows the Page Object Model (POM) design pattern, which separates UI interactions from test logic for clarity and maintainability.

### Project folders

- **pages/**  
  Contains classes representing each application page (e.g., LoginPage, TasksPage), encapsulating elements and actions.

- **config/**  
  Stores configuration values such as test URLs, timeouts, and a credential file for the test environment.

- **tests/**  
  Contains the Pytest test cases.

- **driver/**  
  Manages the WebDriver configuration.  
  Selenium Manager was used, so no manual driver installation is required.

### Why POM?

POM improves the automation structure by:
- Reducing duplicated code  
- Improving readability and maintainability  
- Simplifying future changes to the UI  
- Keeping test logic separated from page interactions

---

## Technologies Used

- Python 3.x  
- Selenium WebDriver (via Selenium Manager, no manual ChromeDriver needed)  
- Pytest  
- Google Chrome / Chromium  

---

## Installation

Although the original project did not include a virtual environment, it is recommended for best practices.

### 1. Clone the repository
git clone <repository-url>
cd simple-practice-interview-exercise


### 2. (Optional) Create and activate a virtual environment
python -m venv venv
source venv/bin/activate # macOS / Linux
venv\Scripts\activate # Windows


### 3. Install dependencies  
Since the original project did not include a requirements.txt, the following dependencies are suggested:

- selenium  
- pytest  

Install them with:

pip install selenium
pip install pytest

---

## Running the Tests

The tests can be executed with a simple Pytest command:

pytest


No additional arguments are required.

---

## Credential Configuration

Inside the config/ folder, there is a file credentials.py that contains:

- TEST_USERNAME  
- TEST_PASSWORD 

Important:  
Do not store real credentials in the repository. Use environment variables or a file excluded from version control.

---

## Additional Notes

- Selenium Manager was used, so no ChromeDriver installation is needed.  
- The project structure and code were written with clarity in mind, suitable for a technical interview demonstration.  
- Pytest is used as the test runner.  
