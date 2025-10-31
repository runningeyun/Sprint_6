from selenium.webdriver.common.by import By


class MainPageLocators:
    """Локаторы главной страницы"""

    YANDEX_LOGO = (By.CSS_SELECTOR, 'img[alt="Yandex"]')
    SCOOTER_LOGO = (By.CSS_SELECTOR, 'img[alt="Scooter"]')
    TOP_ORDER_BUTTON = (By.XPATH, '//div[contains(@class, "Header_Nav")]/button[contains(text(), "Заказать")]')  # Кнопка "Заказать" в правом верхнем углу главной страницы
    MIDDLE_ORDER_BUTTON = (By.XPATH, '//div[contains(@class, "Home_FinishButton")]/button[contains(text(), "Заказать")]')  # Кнопка "Заказать" по середине главной страницы


class FaqLocators:
    """Локаторы раздела FAQ"""

    FIRST_QUESTION = (By.ID, 'accordion__heading-0')
    FIRST_ANSWER = (By.ID, 'accordion__panel-0')
    SECOND_QUESTION = (By.ID, 'accordion__heading-1')
    SECOND_ANSWER = (By.ID, 'accordion__panel-1')
    THIRD_QUESTION = (By.ID, 'accordion__heading-2')
    THIRD_ANSWER = (By.ID, 'accordion__panel-2')
    FOURTH_QUESTION = (By.ID, 'accordion__heading-3')
    FOURTH_ANSWER = (By.ID, 'accordion__panel-3')
    FIFTH_QUESTION = (By.ID, 'accordion__heading-4')
    FIFTH_ANSWER = (By.ID, 'accordion__panel-4')
    SIXTH_QUESTION = (By.ID, 'accordion__heading-5')
    SIXTH_ANSWER = (By.ID, 'accordion__panel-5')
    SEVENTH_QUESTION = (By.ID, 'accordion__heading-6')
    SEVENTH_ANSWER = (By.ID, 'accordion__panel-6')
    EIGHTH_QUESTION = (By.ID, 'accordion__heading-7')
    EIGHTH_ANSWER = (By.ID, 'accordion__panel-7')
