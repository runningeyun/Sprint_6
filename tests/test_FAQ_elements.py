
from pages.main_page import MainPage
from helpers import wait_for_element_visible
import data
import pytest
import allure


class TestFaqElements:

    @allure.title('Проверка выпадающих списков в разделе "Вопросы о важном"')
    @allure.description('При нажатии на вопрос должен открываться текст с ответом')
    @pytest.mark.parametrize('question, answer', zip(data.FAQ_questions, data.FAQ_answers))
    def test_check_FAQ_accordion(self, driver, question, answer):
        main_page = MainPage(driver)
        main_page.get_page()
        main_page.scroll_to_FAQ()
        main_page.click_on_FAQ_element(question)
        wait_for_element_visible(driver, answer)
        element = driver.find_element(*answer)
        assert element.is_displayed()
