from locators.order_page_locators import OrderFirstPageLocators
from locators.main_page_locators import FaqLocators


USER_1 = {
    'name': 'Александр',
    'surname': 'Александров',
    'address': 'г. Москва, ул. Простая, 77',
    'station': OrderFirstPageLocators.METRO_STATION_SOKOLNIKI,
    'number': '+79991231212'
    }

USER_2 = {
    'name': 'Василий',
    'surname': 'Васильев',
    'address': 'г. Москва, ул. Сложная, 67',
    'station': OrderFirstPageLocators.METRO_STATION_VYKHINO,
    'number': '+79993212121'
    }

FAQ_questions = [
    FaqLocators.FIRST_QUESTION,
    FaqLocators.SECOND_QUESTION,
    FaqLocators.THIRD_QUESTION,
    FaqLocators.FOURTH_QUESTION,
    FaqLocators.FIFTH_QUESTION,
    FaqLocators.SIXTH_QUESTION,
    FaqLocators.SEVENTH_QUESTION,
    FaqLocators.EIGHTH_QUESTION
    ]

FAQ_answers = [
    FaqLocators.FIRST_ANSWER,
    FaqLocators.SECOND_ANSWER,
    FaqLocators.THIRD_ANSWER,
    FaqLocators.FOURTH_ANSWER,
    FaqLocators.FIFTH_ANSWER,
    FaqLocators.SIXTH_ANSWER,
    FaqLocators.SEVENTH_ANSWER,
    FaqLocators.EIGHTH_ANSWER
    ]
