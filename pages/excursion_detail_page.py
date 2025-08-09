from selenium.webdriver.common.by import By
from .base_page import BasePage

class ExcursionDetailPage(BasePage):
    # URL will be dynamic depending on excursion
    PERSON_COUNT_INPUT = (By.CSS_SELECTOR, "input[name='persons'], input[type='number']")
    PRICE_ELEMENT = (By.CSS_SELECTOR, ".price, .calculator .price")
    MIN_PERSONS = (By.CSS_SELECTOR, ".calculator .min-persons")
    MAX_PERSONS = (By.CSS_SELECTOR, ".calculator .max-persons")
    ERROR_MSG = (By.CSS_SELECTOR, ".calculator .error")
    DISCOUNT_ELEMENT = (By.CSS_SELECTOR, ".calculator .discount")

    def set_persons(self, count):
        self.send_keys(*self.PERSON_COUNT_INPUT, text=str(count))

    def get_price(self):
        try:
            return self.get_text(*self.PRICE_ELEMENT)
        except Exception:
            return None

    def get_min_max(self):
        try:
            mn = self.get_text(*self.MIN_PERSONS)
            mx = self.get_text(*self.MAX_PERSONS)
            return mn, mx
        except Exception:
            return None, None

    def get_error(self):
        try:
            return self.get_text(*self.ERROR_MSG)
        except Exception:
            return None

    def get_discount(self):
        try:
            return self.get_text(*self.DISCOUNT_ELEMENT)
        except Exception:
            return None
