from selenium.webdriver.common.by import By


class OrderFirstPageLocators:
    """Локаторы первой страницы создания заказа"""

    NAME_INPUT = (By.CSS_SELECTOR, 'input[placeholder*="Имя"]')
    SURNAME_INPUT = (By.CSS_SELECTOR, 'input[placeholder*="Фамилия"]')
    ADDRESS_INPUT = (By.CSS_SELECTOR, 'input[placeholder*="Адрес"]')
    METRO_INPUT = (By.CSS_SELECTOR, 'input[placeholder*="метро"]')
    METRO_STATION_SOKOLNIKI = (By.XPATH, '//*[text()="Сокольники"]')
    METRO_STATION_VYKHINO = (By.XPATH, '//*[text()="Выхино"]')
    PHONE_NUMBER = (By.CSS_SELECTOR, 'input[placeholder*="Телефон"]')
    BUTTON_NEXT = (By.XPATH, '//div[contains(@class, "NextButton")]/button[text()="Далее"]')


class OrderSecondPageLocators:
    """Локаторы второй страницы создания заказа"""

    ORDER_DATE_INPUT = (By.CSS_SELECTOR, 'input[placeholder*="привезти"]')
    SET_ORDER_DATE = (By.XPATH, '//div[contains(@class, "react-datepicker__day--today")]')
    ORDER_DURATION = (By.XPATH, '//div[contains(@class, "Dropdown-placeholder") and contains(text(), "Срок аренды")]')
    RENTAL_PERIOD = (By.XPATH, '//div[contains(@class, "Dropdown-option") and contains(text(), "двое суток")]')
    SCOOTER_TYPE = (By.ID, 'grey')
    ORDER_BUTTON = (By.XPATH, '//div[contains(@class, "Order_Buttons")]/button[text()="Заказать"]')


class OrderPopUpFieldsLocators:
    """Локаторы всплывающих окон при завершении заказа"""

    CONFIRM_ORDER_BUTTON = (By.XPATH, '//div[contains(@class, "Order_Buttons")]/button[text()="Да"]')
    CHECK_STATUS_BUTTON = (By.XPATH, '//div[contains(@class, "Order_NextButton")]/button[text()="Посмотреть статус"]')
