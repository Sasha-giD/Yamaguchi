import pytest
from pages.product_page import ProductPage
from pages.cart_page import CartPage


@pytest.mark.ui
def test_remove_product_from_cart(driver):
    """Тест № 2. Удаление товара из корзины."""
    # Подготовка: корзина с одним товаром
    product = ProductPage(driver)
    product.open()
    product.add_to_cart()
    product.go_to_cart()

    cart = CartPage(driver)
    assert cart.get_header_counter_text() == "1", "Подготовка не удалась: корзина пуста"

    # Удаление товара
    cart.remove_first_item()

    # Проверка корректности результата
    cart.wait_counter_value("0")
    assert cart.is_empty(), "Товар не удалился из корзины"
    assert cart.get_header_counter_text() == "0", "В корзине остался элемент после удаления"
