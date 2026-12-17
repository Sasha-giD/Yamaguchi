from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage
import config


class CartPage(BasePage):
    CART_ITEMS = (By.CSS_SELECTOR, "span.header-cart__counter")
    ITEM_NAME = (By.CSS_SELECTOR, "a.product__description__name")
    ITEM_QUANTITY = (By.CSS_SELECTOR, "div.product__quantity__value")
    EMPTY_CART = (By.CSS_SELECTOR, "p.empty-cart__paragraph")
    REMOVE_BUTTON = (By.CSS_SELECTOR, "div.prod-remove-new")

    def open(self):
        self.open(config.CART_URL)
        return self

    def get_header_counter_text(self) -> str:
        element = self.find_present(self.CART_ITEMS)
        return (element.get_attribute("textContent") or "").strip()

    def get_first_item_name(self) -> str:
        element = self.find_present(self.ITEM_NAME)
        return (element.get_attribute("textContent") or "").strip()

    def get_first_item_quantity(self) -> str:
        element = self.find_present(self.ITEM_QUANTITY)
        return (element.get_attribute("textContent") or "").strip()

    def remove_first_item(self):
        self.click(self.REMOVE_BUTTON)
        alert = self.wait.until(EC.alert_is_present())
        alert.accept()      # нажать «ОК»
    
    def wait_counter_value(self, value: str, timeout: int = 10):
        """Ждёт, пока счётчик в шапке покажет указанное значение."""
        WebDriverWait(self.driver, timeout).until(
            lambda d: self.get_header_counter_text() == value,
            message=f"Счётчик в шапке так и не показал '{value}' за {timeout} сек."
        )
        
    def is_empty(self) -> bool:
        return self.is_visible(self.EMPTY_CART)
