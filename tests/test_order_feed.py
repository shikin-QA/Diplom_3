import allure
import time
import pytest
from pages.order_feed_page import OrderFeedPage


@allure.feature("Лента заказов")
class TestOrderFeed:

    @allure.title("Увеличение счётчика 'Выполнено за всё время'")
    def test_total_completed_counter_increases(self, authorized_user, driver, request):
        # Если запущен Firefox, пропускаем с отметкой "ожидаемый баг"
        if request.node.callspec.params['driver'] == 'firefox':
            pytest.xfail("Баг стенда: блок статистики (счетчики) не рендерится в Firefox")

        feed_page = OrderFeedPage(driver)
        
        authorized_user.go_to_order_feed()
        time.sleep(3) 
        counter_before = feed_page.get_total_completed()
        
        authorized_user.go_to_constructor()
        authorized_user.place_order()
        
        authorized_user.go_to_order_feed()
        time.sleep(3)
        counter_after = feed_page.get_total_completed()
        
        assert counter_after > counter_before, f"Счётчик не вырос. Было {counter_before}, стало {counter_after}"

    @allure.title("Увеличение счётчика 'Выполнено за сегодня'")
    def test_today_completed_counter_increases(self, authorized_user, driver, request):
        # Если запущен Firefox, пропускаем с отметкой "ожидаемый баг"
        if request.node.callspec.params['driver'] == 'firefox':
            pytest.xfail("Баг стенда: блок статистики (счетчики) не рендерится в Firefox")

        feed_page = OrderFeedPage(driver)
        
        authorized_user.go_to_order_feed()
        time.sleep(3)
        counter_before = feed_page.get_today_completed()
        
        authorized_user.go_to_constructor()
        authorized_user.place_order()
        
        authorized_user.go_to_order_feed()
        time.sleep(3)
        counter_after = feed_page.get_today_completed()
        
        assert counter_after > counter_before, f"Счётчик не вырос. Было {counter_before}, стало {counter_after}"

    @allure.title("Появление номера заказа в разделе 'В работе'")
    def test_order_number_in_progress(self, authorized_user, driver):
        # Этот тест работает в Firefox, так как он проверяет только список, а не счетчики
        feed_page = OrderFeedPage(driver)
        
        authorized_user.go_to_constructor()
        order_number = authorized_user.place_order()
        
        authorized_user.go_to_order_feed()
        time.sleep(3)
        
        in_progress_orders = feed_page.get_in_progress_orders()
        
        clean_order_number = order_number.lstrip('0')
        clean_in_progress = [num.lstrip('0') for num in in_progress_orders]
        
        assert clean_order_number in clean_in_progress, \
            f"Заказ {order_number} не найден в 'В работе'. Оригинальный список: {in_progress_orders}"