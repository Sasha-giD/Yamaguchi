from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import config


class ProductPage(BasePage):
    TITLE = (By.CSS_SELECTOR, "h1.landing_card-24__name")
    ADD_TO_CART = (By.XPATH, "//button[contains(., 'В корзину')]")
    GO_TO_CART = (By.XPATH, "//button[contains(., 'корзин')]")

    def open(self, url: str = config.PRODUCT_URL):
        self.driver.get(url)

    def get_title(self) -> str:
        return self.find(self.TITLE).text.strip()
    
    def add_to_cart(self):
        self.click(self.ADD_TO_CART)

    def go_to_cart(self):
        self.click(self.GO_TO_CART)
