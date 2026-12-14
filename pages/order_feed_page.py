import allure
from pages.base_page import BasePage
from locators.order_feed_locators import OrderFeedLocators


class OrderFeedPage(BasePage):
    @allure.step("Получение счётчиков «Выполнено за всё время» и «за сегодня»")
    def get_counters(self):
        script = """
            var elements = document.querySelectorAll('p[class*="OrderFeed_number"]');
            return Array.from(elements).map(el => el.innerText);
        """
        self.wait_for_condition(lambda d: len(self.execute_script(script)) >= 2)
        texts = self.execute_script(script)
        numbers = [int(t.strip()) for t in texts[:2] if t.strip().isdigit()]
        return numbers

    @allure.step("Получение счётчика «Выполнено за всё время»")
    def get_total_completed(self):
        return self.get_counters()[0]

    @allure.step("Получение счётчика «Выполнено за сегодня»")
    def get_today_completed(self):
        return self.get_counters()[1]

    @allure.step("Ожидание увеличения счётчика «Выполнено за всё время»")
    def wait_total_completed_increase(self, previous_value, timeout=15):
        self.wait_for_condition(
            lambda d: self.get_total_completed() > previous_value,
            timeout=timeout,
        )

    @allure.step("Ожидание увеличения счётчика «Выполнено за сегодня»")
    def wait_today_completed_increase(self, previous_value, timeout=15):
        self.wait_for_condition(
            lambda d: self.get_today_completed() > previous_value,
            timeout=timeout,
        )

    @allure.step("Получение списка заказов в разделе «В работе»")
    def get_in_progress_orders(self):
        elements = self.find_elements(OrderFeedLocators.IN_PROGRESS_LIST)
        return [el.text for el in elements]

    @allure.step("Ожидание появления заказа в разделе «В работе»")
    def wait_order_in_progress(self, order_number, timeout=15):
        clean_number = order_number.lstrip('0')
        self.wait_for_condition(
            lambda d: clean_number in [n.lstrip('0') for n in self.get_in_progress_orders()],
            timeout=timeout,
        )