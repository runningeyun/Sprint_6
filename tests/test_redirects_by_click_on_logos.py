from pages.main_page import MainPage
from pages.base_page import BasePage
from pages.order_page import OrderPage
from helpers import wait_for_element_visible, wait_for_new_tab, wait_for_new_url
from locators.base_page_locators import BaseLocators
from locators.order_page_locators import OrderFirstPageLocators
import allure


class TestLogosRedirects:

    @allure.title('Проверка перенаправления на главную страницу при нажатии на логотип самоката')
    def test_click_scooter_logo_redirects_to_homepage(self, driver):
        order_page = OrderPage(driver)
        base_page = BasePage(driver)
        order_page.get_page()
        wait_for_element_visible(driver, OrderFirstPageLocators.NAME_INPUT)
        base_page.scooter_logo_click()
        wait_for_element_visible(driver, BaseLocators.SCOOTER_LOGO)
        assert driver.current_url == BaseLocators.MAIN_PAGE_URL

    @allure.title('Проверка перенаправления на главную страницу Дзена при нажатии на логотип яндекса')
    @allure.description('При нажатии на логотип главная страница Дзена должна открыться в новой вкладке')
    def test_click_yandex_logo_redirects_to_dzen(self, driver):
        main_page = MainPage(driver)
        base_page = BasePage(driver)
        main_page.get_page()
        wait_for_element_visible(driver, BaseLocators.SCOOTER_LOGO)
        base_page.yandex_logo_click()
        original_window = driver.current_window_handle
        wait_for_new_tab(driver)
        for handle in driver.window_handles:
            if handle != original_window:
                driver.switch_to.window(handle)
                break
        wait_for_new_url(driver)
        assert 'dzen.ru' in driver.current_url
