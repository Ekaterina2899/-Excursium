from selenium.webdriver.common.by import By
from .base_page import BasePage

class RegistrationPage(BasePage):
    URL = "https://excursium.com/register"  # may need update

    EMAIL = (By.NAME, "email")
    PASSWORD = (By.NAME, "password")
    FIRSTNAME = (By.NAME, "first_name")
    LASTNAME = (By.NAME, "last_name")
    PHONE = (By.NAME, "phone")
    SUBMIT = (By.CSS_SELECTOR, "button[type='submit']")
    SUCCESS_MSG = (By.CSS_SELECTOR, ".success, .alert-success")

    def open(self):
        super().open(self.URL)

    def register(self, email, password, first_name="Test", last_name="User", phone="79990001122"):
        self.send_keys(*self.EMAIL, text=email)
        self.send_keys(*self.PASSWORD, text=password)
        self.send_keys(*self.FIRSTNAME, text=first_name)
        self.send_keys(*self.LASTNAME, text=last_name)
        self.send_keys(*self.PHONE, text=phone)
        self.click(*self.SUBMIT)

    def get_success_message(self):
        try:
            return self.get_text(*self.SUCCESS_MSG)
        except Exception:
            return None
