from config.urls import LOGIN_URL
from config.locators import LoginLocators

class LoginPage:
    def __init__(self, driver):
        self.driver = driver

    def load(self):
        self.driver.get(LOGIN_URL)

    def login(self, email, password):
        self.driver.find_element(*LoginLocators.EMAIL_INPUT).send_keys(email)
        self.driver.find_element(*LoginLocators.PASSWORD_INPUT).send_keys(password)
        self.driver.find_element(*LoginLocators.LOGIN_BUTTON).click()
