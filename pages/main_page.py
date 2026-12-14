import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):
    @allure.step("Открытие главной страницы")
    def open(self, url):
        self.open_url(url)

    @allure.step("Переход на вкладку «Конструктор»")
    def go_to_constructor(self):
        self.click(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Переход на вкладку «Лента заказов»")
    def go_to_order_feed(self):
        self.click(MainPageLocators.ORDER_FEED_BUTTON)
        self.wait_for_condition(lambda d: "feed" in self.get_current_url())

    @allure.step("Клик по первому ингредиенту")
    def click_first_ingredient(self):
        self.click(MainPageLocators.FIRST_INGREDIENT)

    @allure.step("Проверка видимости модального окна")
    def is_modal_visible(self):
        return self.is_visible(MainPageLocators.MODAL_WINDOW)

    @allure.step("Закрытие модального окна")
    def close_modal(self):
        self.click(MainPageLocators.MODAL_CLOSE_BUTTON)

    @allure.step("Получение счётчика первого ингредиента")
    def get_first_ingredient_counter(self):
        element = self.find_element(MainPageLocators.FIRST_INGREDIENT_COUNTER)
        text = element.text.strip()
        return int(text) if text.isdigit() else 0

    @allure.step("Перетаскивание первого ингредиента в корзину")
    def drag_and_drop_first_ingredient(self):
        self.drag_and_drop_js(
            MainPageLocators.FIRST_INGREDIENT,
            MainPageLocators.CONSTRUCTOR_BASKET,
        )

    @allure.step("Ожидание увеличения счётчика ингредиента")
    def wait_for_counter_increase(self, previous_value, timeout=15):
        self.wait_for_condition(
            lambda d: self.get_first_ingredient_counter() > previous_value,
            timeout=timeout,
        )

    @allure.step("Авторизация пользователя")
    def login(self, email, password):
        self.click(MainPageLocators.LOGIN_ACCOUNT_BUTTON)
        self.send_keys(MainPageLocators.EMAIL_INPUT, email)
        self.send_keys(MainPageLocators.PASSWORD_INPUT, password)
        self.click(MainPageLocators.LOGIN_SUBMIT_BUTTON)
        self.wait_for_condition(
            lambda d: d.find_elements(*MainPageLocators.PERSONAL_CABINET_BUTTON)
        )

    @allure.step("Оформление заказа и получение его номера")
    def place_order(self):
        self.drag_and_drop_first_ingredient()
        self.click(MainPageLocators.PLACE_ORDER_BUTTON)
        order_number = self.get_text(MainPageLocators.ORDER_MODAL_NUMBER)
        self.close_modal()
        self.wait_until_invisible(MainPageLocators.MODAL_OVERLAY)
        return order_number