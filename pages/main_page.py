from locators.main_page_locators import MainPageLocators, FaqLocators
from locators.base_page_locators import BaseLocators
from pages.base_page import BasePage
import allure


class MainPage:
    """Действия с элементами на главной странице"""

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Открываем главную страницу сайта')
    def get_page(self):
        self.driver.get(BaseLocators.MAIN_PAGE_URL)

    @allure.step('Нажимаем на кнопку "Заказать", которая находится по середине страницы')
    def click_on_order_button(self):
        self.driver.find_element(*MainPageLocators.ORDER_BUTTON).click()

    @allure.step('Нажатие на кнопку')
    def click_on_button(self, button):
        base_page = BasePage(self.driver)
        if button == 'top':
            base_page.order_button_click()
        else:
            element = self.driver.find_element(*MainPageLocators.ORDER_BUTTON)
            self.driver.execute_script('arguments[0].scrollIntoView()', element)
            self.click_on_order_button()

    @allure.step('Скролл до раздела с важными вопросами и ответами')
    def scroll_to_FAQ(self):
        element = self.driver.find_element(*FaqLocators.FIRST_QUESTION)
        self.driver.execute_script('arguments[0].scrollIntoView()', element)

    @allure.step('Нажимаем на вопрос')
    def click_on_FAQ_element(self, element):
        self.driver.find_element(*element).click()
