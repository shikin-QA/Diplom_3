from selenium.webdriver.common.by import By


class OrderFeedLocators:
    # Раздел «В работе» (список номеров заказов)
    IN_PROGRESS_LIST = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady__')]/li")