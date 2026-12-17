import pytest
import config
import requests
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup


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
    response = requests.get(config.PRODUCT_URL, headers=config.HEADERS,
                            timeout=config.TIMEOUT)
    assert response.status_code == 200, \
        f"Ожидался 200, получен {response.status_code}"
    response.encoding = "utf-8"          # Битрикс без этого даёт кракозябры
    soup = BeautifulSoup(response.text, "html.parser")
    return response, soup
