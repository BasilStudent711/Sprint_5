import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="Выбор браузера: chrome или firefox")


@pytest.fixture
def driver(request):
    """Фикстура для инициализации и закрытия браузера (по умолчанию Google Chrome)"""
    browser_name = request.config.getoption("--browser")
    if browser_name == "firefox":
        browser = webdriver.Firefox()
    else:
        browser = webdriver.Chrome()
    browser.maximize_window()
    yield browser
    browser.quit()