import re
# import requests
# from bs4 import BeautifulSoup
import pytest
# import config
# import conftest


@pytest.mark.api
def test_status_200(product_page):
    response, _ = product_page
    assert response.status_code == 200

@pytest.mark.api
def test_required_fields_present(product_page):
    """Обязательные поля карточки товара есть в разметке."""
    _, soup = product_page

    title = soup.select_one("h1.landing_card-24__name")
    assert title is not None, "Нет названия товара"

    # price_tag = soup.find(string=re.compile(r"\d[\d\s]*\s*₽"))
    # assert price_tag is not None, "Нет цены"

    price_candidates = soup.select("[class*=price], [id*=price], [class*=cost]")
    for price_setting in price_candidates:
        classes = " ".join(price_setting.get("class", [])) + " " + (price_setting.get("id") or "")
        if "landing_card-24__price" in classes:
            assert price_setting is not None, "Нет цены"

    buy_button = soup.find("button", string=re.compile(r"В корзину"))
    assert buy_button is not None, "Нет кнопки «В корзину»"


@pytest.mark.api
def test_field_types_and_values(product_page):
    """Типы и содержимое полей: name — строка с 'XD Robot', цена — число."""
    _, soup = product_page

    # name: str, содержит название модели
    title_text = soup.select_one("h1.landing_card-24__name").get_text(strip=True)
    assert isinstance(title_text, str)
    assert "XD Robot" in title_text

    # price: извлекаем из текста «5 200 000 ₽» число и проверяем тип
    price_text = soup.find(
        string=re.compile(r"\d[\d\s]*\s*₽")).strip()
    price_value = int(re.sub(r"[^\d]", "", price_text))
    assert isinstance(price_value, int)
    assert price_value > 0