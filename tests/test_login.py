from pages.login_page import LoginPage

def test_valid_login(driver):
    login = LoginPage(driver)
    login.open()
    login.login("student", "Password123")

    assert "error" not in driver.page_source
    driver.save_screenshot("screenshots/valid_login.png")

def test_invalid_login(driver):
    login = LoginPage(driver)
    login.open()
    login.login("wronguser", "wrongpass")

    error = login.get_error()
    assert "Your username is invalid!" in error
    driver.save_screenshot("screenshots/invalid_login.png")

