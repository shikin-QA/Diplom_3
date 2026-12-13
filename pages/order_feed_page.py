from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators.order_feed_locators import OrderFeedLocators


class OrderFeedPage(BasePage):
    def get_counters(self):
        # JavaScript находит все элементы с классом, содержащим "OrderFeed_number"
        script = """
            var elements = document.querySelectorAll('p[class*="OrderFeed_number__"]');
            return Array.from(elements).map(el => el.innerText);
        """
        # Ждем до 20 секунд, пока скрипт не вернет хотя бы 2 элемента (два счетчика)
        WebDriverWait(self.driver, 20).until(
            lambda d: len(d.execute_script(script)) >= 2
        )
        texts = self.driver.execute_script(script)
        
        # Возвращаем список чисел
        return [int(text.strip()) for text in texts]

    def get_total_completed(self):
        return self.get_counters()[0]

    def get_today_completed(self):
        return self.get_counters()[1]

    def get_in_progress_orders(self):
        elements = WebDriverWait(self.driver, 15).until(
            EC.presence_of_all_elements_located(OrderFeedLocators.IN_PROGRESS_LIST)
        )
        return [el.text for el in elements]