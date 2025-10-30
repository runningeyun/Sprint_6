from selenium.webdriver.common.by import By


class BaseLocators:

    MAIN_PAGE_URL = 'https://qa-scooter.praktikum-services.ru/'
    ORDER_URL = 'https://qa-scooter.praktikum-services.ru/order'
    YANDEX_LOGO = (By.CSS_SELECTOR, 'img[alt="Yandex"]')
    SCOOTER_LOGO = (By.CSS_SELECTOR, 'img[alt="Scooter"]')
    ORDER_BUTTON = (By.XPATH, '//div[contains(@class, "Header_Nav")]/button[contains(text(), "Заказать")]')  # Кнопка "Заказать" в правом верхнем углу страницы
