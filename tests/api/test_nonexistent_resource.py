import re
import requests
import pytest
import config



@pytest.mark.api
def test_nonexistent_resource():
    """Несуществующий ресурс: сервер корректно сообщает об отсутствии страницы."""
    response = requests.get(
        config.NONEXISTENT_URL, headers=config.HEADERS,
                            timeout=config.TIMEOUT)

    # Сервер не должен отдавать 200 на несуществующий путь:
    # допустимы честный 404 или редирект на страницу ошибки
    assert response.status_code in (404, 302), \
        f"Ожидался 404 или 302, получен {response.status_code} для {config.NONEXISTENT_URL}"

    # Тело — HTML-страница ошибки, а не пустота или чужой формат
    assert "text/html" in response.headers.get("Content-Type", ""), \
        f"Ожидался text/html, получен {response.headers.get('Content-Type')}"

    # На странице ошибки есть признак «не найдено»
    page = response.text.lower()
    assert any(marker in page for marker in ("404", "не найдена", "не найден", "не существует")), \
        "На странице ошибки нет признака «не найдено»"
