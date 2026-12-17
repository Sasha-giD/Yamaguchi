from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open(self, url):
        self.driver.get(url)

    def find_present(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def is_present(self, locator) -> bool:
        try:
            self.find_present(locator)
            return True
        except Exception:
            return False
        
    # def is_visible(self, locator) -> bool:
    #     try:
    #         self.find(locator)
    #         return True
    #     except Exception:
    #         return False
