import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException
from selenium.webdriver.common.by import By


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Ожидание исчезновения оверлея")
    def wait_overlay(self):
        try:
            WebDriverWait(self.driver, 3).until(
                EC.invisibility_of_element_located(
                    (By.XPATH, "//div[contains(@class, 'Modal_modal_overlay')]")
                )
            )
        except TimeoutException:
            pass

    @allure.step("Поиск элемента")
    def find_element(self, locator):
        self.wait_overlay()
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Поиск всех элементов")
    def find_elements(self, locator):
        self.wait_overlay()
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    @allure.step("Клик по элементу")
    def click(self, locator):
        self.wait_overlay()
        element = self.wait.until(EC.element_to_be_clickable(locator))
        try:
            element.click()
        except ElementClickInterceptedException:
            self.execute_script("arguments[0].click();", element)

    @allure.step("Получение текста элемента")
    def get_text(self, locator):
        return self.find_element(locator).text

    @allure.step("Проверка видимости элемента")
    def is_visible(self, locator):
        try:
            self.wait_overlay()
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except Exception:
            return False

    @allure.step("Ожидание исчезновения элемента")
    def wait_until_invisible(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )

    @allure.step("Ожидание выполнения условия")
    def wait_for_condition(self, condition, timeout=15):
        return WebDriverWait(self.driver, timeout).until(condition)

    @allure.step("Выполнение JavaScript")
    def execute_script(self, script, *args):
        return self.driver.execute_script(script, *args)

    @allure.step("Ввод текста в поле")
    def send_keys(self, locator, text):
        self.find_element(locator).send_keys(text)

    @allure.step("Получение текущего URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Открытие страницы")
    def open_url(self, url):
        self.driver.get(url)

    @allure.step("Drag-and-Drop элемента через JavaScript")
    def drag_and_drop_js(self, source_locator, target_locator):
        source = self.find_element(source_locator)
        target = self.find_element(target_locator)
        self.execute_script(
            """
            function simulateDragDrop(sourceNode, destinationNode) {
                var EVENT_TYPES = { DRAG_END: 'dragend', DRAG_START: 'dragstart', DROP: 'drop' };
                function createCustomEvent(type) {
                    var event = new CustomEvent("CustomEvent");
                    event.initCustomEvent(type, true, true, null);
                    event.dataTransfer = { data: {}, setData: function(type, val) { this.data[type] = val }, getData: function(type) { return this.data[type] } };
                    return event;
                }
                function dispatchEvent(node, type, event) {
                    if (node.dispatchEvent) { return node.dispatchEvent(event) }
                    if (node.fireEvent) { return node.fireEvent("on" + type, event) }
                }
                var event = createCustomEvent(EVENT_TYPES.DRAG_START);
                dispatchEvent(sourceNode, EVENT_TYPES.DRAG_START, event);
                var dropEvent = createCustomEvent(EVENT_TYPES.DROP);
                dropEvent.dataTransfer = event.dataTransfer;
                dispatchEvent(destinationNode, EVENT_TYPES.DROP, dropEvent);
                var dragEndEvent = createCustomEvent(EVENT_TYPES.DRAG_END);
                dragEndEvent.dataTransfer = event.dataTransfer;
                dispatchEvent(sourceNode, EVENT_TYPES.DRAG_END, dragEndEvent);
            }
            simulateDragDrop(arguments[0], arguments[1]);
            """,
            source,
            target,
        )