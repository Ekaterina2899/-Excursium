from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url):
        self.driver.get(url)

    def find(self, by, locator):
        return self.wait.until(EC.presence_of_element_located((by, locator)))

    def click(self, by, locator):
        elem = self.wait.until(EC.element_to_be_clickable((by, locator)))
        elem.click()

    def send_keys(self, by, locator, text, clear_first=True):
        elem = self.find(by, locator)
        if clear_first:
            elem.clear()
        elem.send_keys(text)

    def get_text(self, by, locator):
        return self.find(by, locator).text
