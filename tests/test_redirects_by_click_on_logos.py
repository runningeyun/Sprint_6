import allure
from pages.main_page import MainPage
from pages.order_page import OrderPage


class TestLogosRedirects:

    @allure.title('Проверка перенаправления на главную страницу при нажатии на логотип самоката')
    def test_click_scooter_logo_redirects_to_homepage(self, driver):
        order_page = OrderPage(driver)
        main_page = MainPage(driver)
        order_page.get_order_page()
        main_page.scooter_logo_click()
        assert main_page.is_current_url_main_page()

    @allure.title('Проверка перенаправления на главную страницу Дзена при нажатии на логотип яндекса')
    @allure.description('При нажатии на логотип главная страница Дзена должна открыться в новой вкладке')
    def test_click_yandex_logo_redirects_to_dzen(self, driver):
        main_page = MainPage(driver)
        main_page.get_main_page()
        main_page.yandex_logo_click()
        main_page.change_tab()
        main_page.wait_for_new_url()
        assert main_page.is_redirected_to_dzen()
