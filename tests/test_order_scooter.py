import pytest
import allure
import data
from pages.main_page import MainPage
from pages.order_page import OrderPage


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
        main_page.get_main_page()
        main_page.click_on_button(button)
        order_page.fill_first_page(user)
        order_page.fill_second_page()
        order_page.click_confirm_order()
        assert order_page.is_order_finished()
