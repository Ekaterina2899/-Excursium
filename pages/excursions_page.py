from selenium.webdriver.common.by import By
from .base_page import BasePage

class ExcursionsPage(BasePage):
    URL = "https://excursium.com/ekskursii-dlya-shkolnikov/list"

    # Example selectors (need adjustment)
    SEARCH_INPUT = (By.CSS_SELECTOR, "input[type='search'], input[name='q']")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    FILTER_SECTION = (By.CSS_SELECTOR, ".filters")
    FILTER_GROUP = (By.CSS_SELECTOR, ".filter-group")
    SHOW_MORE_BTN = (By.XPATH, "//button[contains(text(), 'Показать больше') or contains(text(), 'Показать ещё')]")
    CARD = (By.CSS_SELECTOR, ".excursion-card")

    def open(self):
        super().open(self.URL)

    def search(self, text):
        self.send_keys(*self.SEARCH_INPUT, text=text)
        self.click(*self.SEARCH_BUTTON)

    def get_filters(self):
        return self.driver.find_elements(*self.FILTER_GROUP)

    def click_show_more(self):
        self.click(*self.SHOW_MORE_BTN)

    def get_cards(self):
        return self.driver.find_elements(*self.CARD)
