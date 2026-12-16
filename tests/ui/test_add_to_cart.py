import pytest
from pages.product_page import ProductPage
from pages.cart_page import CartPage


@pytest.mark.ui
def test_add_product_to_cart(driver):
    """Тест № 1. Добавление товара в корзину."""
    product = ProductPage(driver)
    product.open()

    # Шаг 1. Открыта карточка доступного товара
    assert "XD Robot" in product.get_title(), "Карточка товара не открылась"
    assert product.is_visible(product.ADD_TO_CART), "Кнопка 'В корзину' не найдена"

    # Шаг 2. Добавить товар в корзину
    product.add_to_cart()
    product.go_to_cart()

    # Шаг 3. Проверить наличие, название и количество
    cart = CartPage(driver)
    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element(CartPage.CART_ITEMS, "1")
    )
    assert cart.get_header_counter_text() == "1", "Счётчик в шапке не показывает 1 товар"

    name = cart.get_first_item_name()
    assert "XD Robot" in name, f"Название товара не совпадает: {name}"

    quantity = cart.get_first_item_quantity()
    assert quantity == "1", f"Ожидалось количество 1, получено: {quantity}"
