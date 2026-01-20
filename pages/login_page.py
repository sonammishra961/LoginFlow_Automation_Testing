from selenium.webdriver.common.by import By

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.url = "https://practicetestautomation.com/practice-test-login/"

        self.username = (By.ID, "username")
        self.password = (By.ID, "password")
        self.login_button = (By.ID, "submit")
        self.error_message = (By.ID, "error")

    def open(self):
        self.driver.get(self.url)

    def login(self, user, pwd):
        self.driver.find_element(*self.username).clear()
        self.driver.find_element(*self.username).send_keys(user)

        self.driver.find_element(*self.password).clear()
        self.driver.find_element(*self.password).send_keys(pwd)

        self.driver.find_element(*self.login_button).click()

    def get_error(self):
        return self.driver.find_element(*self.error_message).text



