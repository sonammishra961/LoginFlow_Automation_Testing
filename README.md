# LoginFlow_Automation_Testing


##Website
[https://practicetestautomation.com/practice-test-login/](https://practicetestautomation.com/practice-test-login/)

---

##Tech Stack
- Python
- Selenium
- Pytest
- Page Object Model (POM)

---

##Project Structure

LoginFlow_Automation_Testing/
│
├── pages/
│ └── login_page.py # Page Object Model for login
│
├── tests/
│ └── test_login.py # Valid & Invalid login tests
│
├── utils/
│ └── driver_setup.py # Browser setup
│
├── screenshots/ # Screenshots of test results
├── conftest.py # Pytest fixtures for browser
└── requirements.txt # Project dependencies
---

##Features
- Automates **login functionality**  
- Valid login scenario  
- Invalid login scenario  
- Captures screenshots for evidence  
- Uses **Page Object Model** for maintainable code  

---

## How to Run

1. Clone the repository:

```bash
git clone <YOUR_REPO_URL>
cd LoginFlow_Automation_Testing
Create & activate virtual environment (optional but recommended):

bash
Copy code
python -m venv .venv
.venv\Scripts\activate    # Windows
# source .venv/bin/activate  # Mac/Linux
Install required packages:

pip install -r requirements.txt


Run tests:

pytest -v -s


Screenshots for tests will be saved in the screenshots/ folder.