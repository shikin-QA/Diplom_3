import allure

from locators.main_page_locators import MainPageLocators


@allure.feature("Основная функциональность")
class TestMainFunctionality:

    @allure.title("Переход на Конструктор")
    def test_go_to_constructor(self, main_page):
        main_page.go_to_order_feed()
        main_page.go_to_constructor()
        assert "feed" not in main_page.get_current_url().lower()

    @allure.title("Переход на Ленту заказов")
    def test_go_to_order_feed(self, main_page):
        main_page.go_to_order_feed()
        assert "feed" in main_page.get_current_url().lower()

    @allure.title("Открытие модального окна ингредиента")
    def test_ingredient_modal_opens(self, main_page):
        main_page.click_first_ingredient()
        assert main_page.is_modal_visible()

    @allure.title("Закрытие модального окна по крестику")
    def test_ingredient_modal_closes(self, main_page):
        main_page.click_first_ingredient()
        assert main_page.is_modal_visible()
        main_page.close_modal()
        main_page.wait_until_invisible(MainPageLocators.MODAL_OVERLAY)
        assert not main_page.is_modal_visible()

    @allure.title("Увеличение счётчика ингредиента при добавлении")
    def test_ingredient_counter_increases(self, main_page):
        counter_before = main_page.get_first_ingredient_counter()
        main_page.drag_and_drop_first_ingredient()
        main_page.wait_for_counter_increase(counter_before)
        counter_after = main_page.get_first_ingredient_counter()
        assert counter_after > counter_before, (
            f"Счётчик не увеличился. Было {counter_before}, стало {counter_after}"
        )