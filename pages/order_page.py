from locators.order_page_locators import OrderFirstPageLocators, OrderSecondPageLocators, OrderPopUpFieldsLocators
from locators.base_page_locators import BaseLocators
import allure


class OrderPage:
    """Действия с элементами на странице оформления заказа"""

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Открываем страницу для создания заказа')
    def get_page(self):
        self.driver.get(BaseLocators.ORDER_URL)

    @allure.step('Вводим Имя')
    def set_name(self, name):
        self.driver.find_element(*OrderFirstPageLocators.NAME_INPUT).send_keys(name)

    @allure.step('Вводим фамилию')
    def set_surname(self, surname):
        self.driver.find_element(*OrderFirstPageLocators.SURNAME_INPUT).send_keys(surname)

    @allure.step('Вводим адрес')
    def set_address(self, address):
        self.driver.find_element(*OrderFirstPageLocators.ADDRESS_INPUT).send_keys(address)

    @allure.step('Указываем станцию метро')
    def set_metro(self, station):
        self.driver.find_element(*OrderFirstPageLocators.METRO_INPUT).click()
        element = self.driver.find_element(*station)
        self.driver.execute_script('arguments[0].scrollIntoView()', element)
        element.click()

    @allure.step('Вводим номер телефона')
    def set_phone_number(self, number):
        self.driver.find_element(*OrderFirstPageLocators.PHONE_NUMBER).send_keys(number)

    @allure.step('Нажимаем на кнопку "Далее"')
    def click_next_button(self):
        self.driver.find_element(*OrderFirstPageLocators.BUTTON_NEXT).click()

    @allure.step('Заполняем поля на первой странице заказа')
    def fill_first_page(self, user):
        self.set_name(user['name'])
        self.set_surname(user['surname'])
        self.set_address(user['address'])
        self.set_metro(user['station'])
        self.set_phone_number(user['number'])
        self.click_next_button()

    @allure.step('Указываем дату доставки самоката')
    def set_date(self):
        self.driver.find_element(*OrderSecondPageLocators.ORDER_DATE_INPUT).click()
        self.driver.find_element(*OrderSecondPageLocators.SET_ORDER_DATE).click()

    @allure.step('Указываем срок аренды самоката')
    def set_order_duration(self):
        self.driver.find_element(*OrderSecondPageLocators.ORDER_DURATION).click()
        self.driver.find_element(*OrderSecondPageLocators.RENTAL_PERIOD).click()

    @allure.step('Указываем тип самоката')
    def set_scooter_type(self):
        self.driver.find_element(*OrderSecondPageLocators.SCOOTER_TYPE).click()

    @allure.step('Нажимаем кнопку завершения заказа')
    def click_finish_order(self):
        self.driver.find_element(*OrderSecondPageLocators.ORDER_BUTTON).click()

    @allure.step('Заполняем поля на второй странице заказа')
    def fill_second_page(self):
        self.set_date()
        self.set_order_duration()
        self.set_scooter_type()
        self.click_finish_order()

    @allure.step('Нажимаем кнопку подтверждения заказа')
    def click_confirm_order(self):
        self.driver.find_element(*OrderPopUpFieldsLocators.CONFIRM_ORDER_BUTTON).click()
