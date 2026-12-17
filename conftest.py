import pytest
import config
import api.api_client
import requests
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-notifications")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()),
                              options=options)
    driver.implicitly_wait(5)
    yield driver
    driver.quit()

@pytest.fixture(scope="module")
def product_page():
    response = requests.get(PRODUCT_URL, headers=HEADERS, timeout=15)
    assert response.status_code == 200, \
        f"Ожидался 200, получен {response.status_code}"
    response.encoding = "utf-8"          # Битрикс без этого даёт кракозябры
    soup = BeautifulSoup(response.text, "html.parser")
    return response, soup


@pytest.mark.api
def test_status_200(product_page):
    response, _ = product_page
    assert response.status_code == 200
