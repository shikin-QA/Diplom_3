import pytest
import requests
import uuid
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

from config import BASE_URL, API_URL
from pages.main_page import MainPage


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    # Если тест помечен маркером firefox_xfail и запущен в Firefox — xfail
    if request.param == "firefox" and request.node.get_closest_marker("firefox_xfail"):
        pytest.xfail("Баг стенда: блок статистики (счётчики) не отображается в Firefox")

    if request.param == "chrome":
        driver = webdriver.Chrome(
            service=ChromeService(ChromeDriverManager().install())
        )
    else:
        driver = webdriver.Firefox(
            service=FirefoxService(GeckoDriverManager().install())
        )
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def main_page(driver):
    page = MainPage(driver)
    page.open(BASE_URL)
    return page


@pytest.fixture
def authorized_user(main_page):
    email = f"test_{uuid.uuid4().hex[:6]}@yandex.ru"
    password = "password123"
    name = "TestUser"

    response = requests.post(
        f"{API_URL}/auth/register",
        json={"email": email, "password": password, "name": name},
    )
    if response.status_code != 200:
        pytest.fail(f"Не удалось создать пользователя: {response.text}")

    main_page.login(email, password)
    return main_page