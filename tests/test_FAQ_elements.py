import pytest
import allure
import data
from pages.main_page import MainPage


class TestFaqElements:

    @allure.title('Проверка выпадающих списков в разделе "Вопросы о важном"')
    @allure.description('При нажатии на вопрос должен открываться текст с ответом')
    @pytest.mark.parametrize('question, answer', zip(data.FAQ_questions, data.FAQ_answers))
    def test_check_FAQ_accordion(self, driver, question, answer):
        main_page = MainPage(driver)
        main_page.get_main_page()
        main_page.scroll_to_FAQ(question)
        main_page.click_on_FAQ_element(question)
        assert main_page.display(answer)
