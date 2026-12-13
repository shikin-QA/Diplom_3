from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException
from selenium.webdriver.common.by import By


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def wait_overlay(self):
        """Ждет исчезновения оверлея модального окна, если он есть."""
        try:
            WebDriverWait(self.driver, 3).until(
                EC.invisibility_of_element_located((By.XPATH, "//div[contains(@class, 'Modal_modal_overlay__')]"))
            )
        except TimeoutException:
            pass

    def find_element(self, locator):
        self.wait_overlay()
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_elements(self, locator):
        self.wait_overlay()
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def click(self, locator):
        self.wait_overlay()
        element = self.wait.until(EC.element_to_be_clickable(locator))
        try:
            element.click()
        except ElementClickInterceptedException:
            # Если Firefox ругается на перекрытие, кликаем через JavaScript
            self.driver.execute_script("arguments[0].click();", element)

    def get_text(self, locator):
        return self.find_element(locator).text

    def is_visible(self, locator):
        try:
            self.wait_overlay()
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except Exception:
            return False

    def wait_until_invisible(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )