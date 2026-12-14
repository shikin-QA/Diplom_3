import allure
import pytest

from pages.order_feed_page import OrderFeedPage


@allure.feature("Лента заказов")
class TestOrderFeed:

    @pytest.mark.firefox_xfail
    @allure.title("Увеличение счётчика 'Выполнено за всё время'")
    def test_total_completed_counter_increases(self, authorized_user, driver):
        feed_page = OrderFeedPage(driver)

        authorized_user.go_to_order_feed()
        counter_before = feed_page.get_total_completed()

        authorized_user.go_to_constructor()
        authorized_user.place_order()

        authorized_user.go_to_order_feed()
        feed_page.wait_total_completed_increase(counter_before)
        counter_after = feed_page.get_total_completed()
        assert counter_after > counter_before, (
            f"Счётчик не вырос. Было {counter_before}, стало {counter_after}"
        )

    @pytest.mark.firefox_xfail
    @allure.title("Увеличение счётчика 'Выполнено за сегодня'")
    def test_today_completed_counter_increases(self, authorized_user, driver):
        feed_page = OrderFeedPage(driver)

        authorized_user.go_to_order_feed()
        counter_before = feed_page.get_today_completed()

        authorized_user.go_to_constructor()
        authorized_user.place_order()

        authorized_user.go_to_order_feed()
        feed_page.wait_today_completed_increase(counter_before)
        counter_after = feed_page.get_today_completed()
        assert counter_after > counter_before, (
            f"Счётчик не вырос. Было {counter_before}, стало {counter_after}"
        )

    @allure.title("Появление номера заказа в разделе 'В работе'")
    def test_order_number_in_progress(self, authorized_user, driver):
        feed_page = OrderFeedPage(driver)

        authorized_user.go_to_constructor()
        order_number = authorized_user.place_order()

        authorized_user.go_to_order_feed()
        feed_page.wait_order_in_progress(order_number)
        in_progress_orders = feed_page.get_in_progress_orders()

        clean_order_number = order_number.lstrip('0')
        clean_in_progress = [num.lstrip('0') for num in in_progress_orders]

        assert clean_order_number in clean_in_progress, (
            f"Заказ {order_number} не найден в 'В работе'. Список: {in_progress_orders}"
        )