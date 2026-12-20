import re
import pytest


@pytest.mark.api
def test_status_200(product_page):
    response, _ = product_page
    assert response.status_code == 200

@pytest.mark.api
def test_required_fields(product_page):
    _, soup = product_page

    title = soup.select_one("h1.landing_card-24__name").get_text(strip=True)
    assert title is not None, "Нет названия товара"
    assert isinstance(title, str)
    assert "XD Robot" in title

    price_candidates = soup.select("[class*=price]")
    for price_setting in price_candidates:
        classes = " ".join(price_setting.get("class", [])) + " "
        if "landing_card-24__price" in classes:
            assert price_setting is not None, "Нет цены"
            price_text = price_setting.get_text(strip=True)
            price_value = int(re.sub(r"[^\d]", "", price_text))
            assert isinstance(price_value, int)
            assert price_value > 0, f"Цена не указана или нулевая: '{price_text}'"

    buy_button = soup.find("button", string=re.compile(r"В корзину"))
    assert buy_button is not None, "Нет кнопки «В корзину»"