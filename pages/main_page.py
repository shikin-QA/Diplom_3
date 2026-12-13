from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
import time

class MainPage(BasePage):
    def open(self, url):
        self.driver.get(url)

    def go_to_constructor(self):
        self.click(MainPageLocators.CONSTRUCTOR_BUTTON)

    def go_to_order_feed(self):
        self.click(MainPageLocators.ORDER_FEED_BUTTON)
        self.wait.until(lambda d: "feed" in d.current_url)

    def click_first_ingredient(self):
        self.click(MainPageLocators.FIRST_INGREDIENT)

    def is_modal_visible(self):
        return self.is_visible(MainPageLocators.MODAL_WINDOW)

    def close_modal(self):
        self.click(MainPageLocators.MODAL_CLOSE_BUTTON)

    def get_first_ingredient_counter(self):
        element = self.find_element(MainPageLocators.FIRST_INGREDIENT_COUNTER)
        text = element.text.strip()
        return int(text) if text.isdigit() else 0

    def drag_and_drop_first_ingredient(self):
        source = self.find_element(MainPageLocators.FIRST_INGREDIENT)
        target = self.find_element(MainPageLocators.CONSTRUCTOR_BASKET)
        self.driver.execute_script("""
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
        """, source, target)

    def login(self, email, password):
        self.click(MainPageLocators.LOGIN_ACCOUNT_BUTTON)
        self.find_element(MainPageLocators.EMAIL_INPUT).send_keys(email)
        self.find_element(MainPageLocators.PASSWORD_INPUT).send_keys(password)
        self.click(MainPageLocators.LOGIN_SUBMIT_BUTTON)
        # Ждем, пока появится кнопка Личного кабинета (признак успешного логина)
        self.wait.until(lambda d: d.find_elements(*MainPageLocators.PERSONAL_CABINET_BUTTON))

    def place_order(self):
        """Добавляет ингредиент, оформляет заказ и возвращает его номер."""
        self.drag_and_drop_first_ingredient()
        self.click(MainPageLocators.PLACE_ORDER_BUTTON)
        time.sleep(2) # Ждем модалку с номером
        order_number = self.get_text(MainPageLocators.ORDER_MODAL_NUMBER)
        self.close_modal()
        self.wait_until_invisible(MainPageLocators.MODAL_OVERLAY)
        return order_number