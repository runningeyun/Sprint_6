import allure
from locators.order_page_locators import OrderFirstPageLocators, OrderSecondPageLocators, OrderPopUpFieldsLocators
from locators.base_page_locators import BaseLocators
from pages.base_page import BasePage


class OrderPage(BasePage):
    """Действия с элементами на странице оформления заказа"""

    @allure.step('Открываем страницу для создания заказа')
    def get_order_page(self):
        self.get_page(BaseLocators.ORDER_URL)
        self.wait_for_name_field()

    @allure.step('Вводим Имя')
    def set_name(self, name):
        self.send_keys(OrderFirstPageLocators.NAME_INPUT, name)

    @allure.step('Вводим фамилию')
    def set_surname(self, surname):
        self.send_keys(OrderFirstPageLocators.SURNAME_INPUT, surname)

    @allure.step('Вводим адрес')
    def set_address(self, address):
        self.send_keys(OrderFirstPageLocators.ADDRESS_INPUT, address)

    @allure.step('Указываем станцию метро')
    def set_metro(self, station):
        self.click(OrderFirstPageLocators.METRO_INPUT)
        self.scroll(station)
        self.click(station)

    @allure.step('Вводим номер телефона')
    def set_phone_number(self, number):
        self.send_keys(OrderFirstPageLocators.PHONE_NUMBER, number)

    @allure.step('Нажимаем на кнопку "Далее"')
    def click_next_button(self):
        self.click(OrderFirstPageLocators.BUTTON_NEXT)

    @allure.step('Заполняем поля на первой странице заказа')
    def fill_first_page(self, user):
        self.wait_for_name_field()
        self.set_name(user['name'])
        self.set_surname(user['surname'])
        self.set_address(user['address'])
        self.set_metro(user['station'])
        self.set_phone_number(user['number'])
        self.click_next_button()

    @allure.step('Указываем дату доставки самоката')
    def set_date(self):
        self.click(OrderSecondPageLocators.ORDER_DATE_INPUT)
        self.click(OrderSecondPageLocators.SET_ORDER_DATE)

    @allure.step('Указываем срок аренды самоката')
    def set_order_duration(self):
        self.click(OrderSecondPageLocators.ORDER_DURATION)
        self.click(OrderSecondPageLocators.RENTAL_PERIOD)

    @allure.step('Указываем тип самоката')
    def set_scooter_type(self):
        self.click(OrderSecondPageLocators.SCOOTER_TYPE)

    @allure.step('Нажимаем кнопку завершения заказа')
    def click_finish_order(self):
        self.click(OrderSecondPageLocators.ORDER_BUTTON)

    @allure.step('Заполняем поля на второй странице заказа')
    def fill_second_page(self):
        self.wait_for_order_date_field()
        self.set_date()
        self.set_order_duration()
        self.set_scooter_type()
        self.click_finish_order()

    @allure.step('Нажимаем кнопку подтверждения заказа')
    def click_confirm_order(self):
        self.click(OrderPopUpFieldsLocators.CONFIRM_ORDER_BUTTON)
        self.wait_for_check_status_button()

    @allure.step('Ожидание появления поля для ввода имени на странице')
    def wait_for_name_field(self):
        self.wait_for_element_visible(OrderFirstPageLocators.NAME_INPUT)

    @allure.step('Ожидание появления поля для указания даты заказа на странице')
    def wait_for_order_date_field(self):
        self.wait_for_element_visible(OrderSecondPageLocators.ORDER_DATE_INPUT)

    @allure.step('Ожидание полного завершения заказа')
    def wait_for_check_status_button(self):
        self.wait_for_element_visible(OrderPopUpFieldsLocators.CHECK_STATUS_BUTTON)

    @allure.step('Проверка завершения заказа')
    def is_order_finished(self):
        return self.is_element_displayed(OrderPopUpFieldsLocators.CHECK_STATUS_BUTTON)
