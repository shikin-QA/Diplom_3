import pytest
import requests
import uuid
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from pages.main_page import MainPage

BASE_URL = "https://stellarburgers.education-services.ru/"
API_URL = "https://stellarburgers.education-services.ru/api"

@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    else:
        driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()))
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
    """Создает уникального пользователя через API и логинит его в UI."""
    email = f"test_{uuid.uuid4().hex[:6]}@yandex.ru"
    password = "password123"
    name = "TestUser"
    
    # Создаем пользователя через API, чтобы не тратить время на UI
    requests.post(f"{API_URL}/auth/register", json={
        "email": email, "password": password, "name": name
    })
    
    # Логинимся через UI
    main_page.login(email, password)
    return main_page