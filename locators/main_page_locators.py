from selenium.webdriver.common.by import By


class MainPageLocators:
    # --- Навигация (без хэшей, через href) ---
    CONSTRUCTOR_BUTTON = (By.XPATH, "//a[@href='/']")
    ORDER_FEED_BUTTON = (By.XPATH, "//a[@href='/feed']")
    LOGIN_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Войти в аккаунт']")
    PERSONAL_CABINET_BUTTON = (By.XPATH, "//a[contains(@href, '/account')]")

    # --- Вкладки ---
    BUNS_TAB = (By.XPATH, "//span[text()='Булки']")
    SAUCES_TAB = (By.XPATH, "//span[text()='Соусы']")
    FILLINGS_TAB = (By.XPATH, "//span[text()='Начинки']")

    # --- Ингредиенты (без хэшей) ---
    FIRST_INGREDIENT = (By.XPATH, "//a[contains(@href, '/ingredient/')]")
    FIRST_INGREDIENT_COUNTER = (
        By.XPATH,
        "//a[contains(@href, '/ingredient/')]//div[contains(@class, 'counter_counter')]",
    )

    # --- Корзина ---
    CONSTRUCTOR_BASKET = (By.XPATH, "//section[contains(@class, 'BurgerConstructor_basket')]")

    # --- Оформление заказа ---
    PLACE_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    ORDER_MODAL_NUMBER = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title')]")

    # --- Форма логина ---
    EMAIL_INPUT = (By.XPATH, "//input[@name='name']")
    PASSWORD_INPUT = (By.XPATH, "//input[@name='Пароль']")
    LOGIN_SUBMIT_BUTTON = (By.XPATH, "//button[text()='Войти']")

    # --- Модальное окно ---
    MODAL_WINDOW = (By.XPATH, "//div[contains(@class, 'Modal_modal')]")
    MODAL_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]")
    MODAL_OVERLAY = (By.XPATH, "//div[contains(@class, 'Modal_modal_overlay')]")