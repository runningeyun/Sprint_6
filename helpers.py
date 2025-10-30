from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
import allure


@allure.step('Ожидание появления элемента на странице')
def wait_for_element_visible(driver, locator, timeout=10):
    return WebDriverWait(driver, timeout).until(ec.visibility_of_element_located(locator))


@allure.step('Ожидание появления новой вкладки')
def wait_for_new_tab(driver, timeout=10):
    return WebDriverWait(driver, timeout).until(lambda d: len(d.window_handles) > 1)


@allure.step('Ожидание открытия страницы на новой вкладке')
def wait_for_new_url(driver, timeout=10):
    return WebDriverWait(driver, timeout).until(ec.url_contains('dzen.ru'))
