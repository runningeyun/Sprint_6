import allure
from locators.main_page_locators import MainPageLocators
from locators.base_page_locators import BaseLocators
from pages.base_page import BasePage


class MainPage(BasePage):
    """Действия с элементами на главной странице"""

    @allure.step('Открываем главную страницу сайта')
    def get_main_page(self):
        self.get_page(BaseLocators.MAIN_PAGE_URL)
        self.wait_for_scooter_logo()

    @allure.step('Нажимаем на кнопку "Заказать", которая находится по середине страницы')
    def click_on_order_button(self):
        self.click(MainPageLocators.MIDDLE_ORDER_BUTTON)

    @allure.step('Нажатие на кнопку')
    def click_on_button(self, button):
        if button == 'top':
            self.order_button_click()
        else:
            self.scroll(MainPageLocators.MIDDLE_ORDER_BUTTON)
            self.click_on_order_button()

    @allure.step('Скролл до раздела с важными вопросами')
    def scroll_to_FAQ(self, locator):
        self.scroll(locator)
        self.wait_for_element_visible(locator)

    @allure.step('Нажимаем на вопрос')
    def click_on_FAQ_element(self, element):
        self.click(element)
        self.wait_for_element_visible(element)

    @allure.step('Нажимаем на кнопку "Заказать" в правом верхнем углу страницы')
    def order_button_click(self):
        self.click(MainPageLocators.TOP_ORDER_BUTTON)

    @allure.step('Нажимаем на логотип яндекса в левом верхнем углу страницы')
    def yandex_logo_click(self):
        self.click(MainPageLocators.YANDEX_LOGO)

    @allure.step('Нажимаем на логотип самоката в левом верхнем углу страницы')
    def scooter_logo_click(self):
        self.click(MainPageLocators.SCOOTER_LOGO)

    @allure.step('Ожидание появления логотипа самоката на странице')
    def wait_for_scooter_logo(self):
        self.wait_for_element_visible(MainPageLocators.SCOOTER_LOGO)

    @allure.step('Проверка отображения ответа')
    def display(self, locator):
        return self.is_element_displayed(locator)

    @allure.step('Проверка перехода на главную страницу')
    def is_current_url_main_page(self):
        self.wait_for_scooter_logo()
        if self.get_url() == BaseLocators.MAIN_PAGE_URL:
            return True
        return False

    @allure.step('Проверка редиректа на главную страницу дзена')
    def is_redirected_to_dzen(self):
        if 'dzen.ru' in self.get_url():
            return True
        return False
