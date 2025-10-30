from locators.base_page_locators import BaseLocators
import allure


class BasePage:
    """Действия с элементами в шапке страницы"""

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Нажимаем на кнопку "Заказать" в правом верхнем углу страницы')
    def order_button_click(self):
        self.driver.find_element(*BaseLocators.ORDER_BUTTON).click()

    @allure.step('Нажимаем на логотип яндекса в левом верхнем углу страницы')
    def yandex_logo_click(self):
        self.driver.find_element(*BaseLocators.YANDEX_LOGO).click()

    @allure.step('Нажимаем на логотип самоката в левом верхнем углу страницы')
    def scooter_logo_click(self):
        self.driver.find_element(*BaseLocators.SCOOTER_LOGO).click()
