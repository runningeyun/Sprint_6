from pages.main_page import MainPage
from pages.order_page import OrderPage
from locators.order_page_locators import OrderFirstPageLocators, OrderSecondPageLocators, OrderPopUpFieldsLocators
from helpers import wait_for_element_visible
import data
import pytest
import allure


class TestOrderScooter:

    @allure.title('Проверка успешного заказа самоката')
    @allure.description('Позитивная проверка заказа самоката с двумя наборами данных и двумя разными точками входа')
    @pytest.mark.parametrize('button, user', [
        ('top', data.USER_1),
        ('bottom', data.USER_2)
    ])
    def test_order_scooter(self, driver, button, user):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        main_page.get_page()
        main_page.click_on_button(button)
        wait_for_element_visible(driver, OrderFirstPageLocators.NAME_INPUT)
        order_page.fill_first_page(user)
        wait_for_element_visible(driver, OrderSecondPageLocators.ORDER_DATE_INPUT)
        order_page.fill_second_page()
        order_page.click_confirm_order()
        wait_for_element_visible(driver, OrderPopUpFieldsLocators.CHECK_STATUS_BUTTON)
        assert driver.find_element(*OrderPopUpFieldsLocators.CHECK_STATUS_BUTTON).is_displayed()
