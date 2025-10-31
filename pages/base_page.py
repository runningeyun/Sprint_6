import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec


class BasePage:

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Открытие страницы сайта')
    def get_page(self, url):
        self.driver.get(url)

    @allure.step('Ищем элемент на странице')
    def find_element(self, locator):
        return self.driver.find_element(*locator)

    @allure.step('Нажатие на кнопку')
    def click(self, locator):
        element = self.find_element(locator)
        element.click()

    @allure.step('Скролл до элемента')
    def scroll(self, locator):
        element = self.find_element(locator)
        self.driver.execute_script('arguments[0].scrollIntoView()', element)

    @allure.step('Ввод данных в поле')
    def send_keys(self, locator, data):
        element = self.find_element(locator)
        element.send_keys(data)

    @allure.step('Ожидание появления элемента {locator} на странице')
    def wait_for_element_visible(self, locator, timeout=10):
        WebDriverWait(self.driver, timeout).until(ec.visibility_of_element_located(locator))

    @allure.step('Ожидание появления новой вкладки')
    def wait_for_new_tab(self, timeout=10):
        WebDriverWait(self.driver, timeout).until(lambda d: len(d.window_handles) > 1)

    @allure.step('Ожидание открытия страницы на новой вкладке')
    def wait_for_new_url(self, timeout=10):
        WebDriverWait(self.driver, timeout).until(ec.url_contains('dzen.ru'))

    @allure.step('Проверка отображения элемента')
    def is_element_displayed(self, locator):
        element = self.find_element(locator)
        return element.is_displayed()

    @allure.step('Получаем url страницы')
    def get_url(self):
        return self.driver.current_url

    @allure.step('Смена вкладки')
    def change_tab(self):
        self.wait_for_new_tab()
        original_window = self.driver.current_window_handle
        for handle in self.driver.window_handles:
            if handle != original_window:
                self.driver.switch_to.window(handle)
                break
