from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import config


class CartPage(BasePage):
    CART_ITEMS = (By.CSS_SELECTOR, ".header-cart__counter, [class*='cart'] [class*='counter']")
    ITEM_NAME = (By.CSS_SELECTOR, ".product__description__name datalayer-click")
    ITEM_QUANTITY = (By.CSS_SELECTOR, ".product__quantity__value number--source")
    EMPTY_CART = (By.CSS_SELECTOR, "p.empty-cart__paragraph")
    REMOVE_BUTTON = (By.CSS_SELECTOR, "div.prod-remove-new")

    def open(self):
        self.open(config.CART_URL)
        return self

    def get_items_count(self) -> str:
        return self.driver.find_elements(*self.CART_ITEMS).text.strip()

    def get_first_item_name(self) -> str:
        return self.find(self.ITEM_NAME).text.strip()

    def get_first_item_quantity(self) -> str:
        element = self.find(self.ITEM_QUANTITY)
        return element.text.strip()

    def remove_first_item(self):
        self.click(self.REMOVE_BUTTON)

    def is_empty(self) -> bool:
        return self.is_visible(self.EMPTY_CART)
