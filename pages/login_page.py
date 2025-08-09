from selenium.webdriver.common.by import By
from .base_page import BasePage

class LoginPage(BasePage):
    URL = "https://excursium.com/login"  # may need update

    EMAIL = (By.NAME, "email")
    PASSWORD = (By.NAME, "password")
    SUBMIT = (By.CSS_SELECTOR, "button[type='submit']")
    ERROR = (By.CSS_SELECTOR, ".error, .alert")

    def open(self):
        super().open(self.URL)

    def login(self, email, password):
        self.send_keys(*self.EMAIL, text=email)
        self.send_keys(*self.PASSWORD, text=password)
        self.click(*self.SUBMIT)

    def get_error(self):
        try:
            return self.get_text(*self.ERROR)
        except Exception:
            return None
