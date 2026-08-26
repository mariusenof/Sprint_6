from selenium.webdriver.common.by import By


class OrderPageLocators:
    NAME_INPUT = (
        By.XPATH,
        "//input[@placeholder='* Имя']"
    )

    SURNAME_INPUT = (
        By.XPATH,
        "//input[@placeholder='* Фамилия']"
    )

    ADDRESS_INPUT = (
        By.XPATH,
        "//input[@placeholder='* Адрес: куда привезти заказ']"
    )

    METRO_INPUT = (
        By.XPATH,
        "//input[@placeholder='* Станция метро']"
    )

    PHONE_INPUT = (
        By.XPATH,
        "//input[@placeholder='* Телефон: на него позвонит курьер']"
    )

    NEXT_BUTTON = (
        By.XPATH,
        "//button[text()='Далее']"
    )

    DATE_INPUT = (
        By.XPATH,
        "//input[@placeholder='* Когда привезти самокат']"
    )

    RENT_PERIOD = (
        By.CLASS_NAME,
        "Dropdown-placeholder"
    )

    COMMENT_INPUT = (
        By.XPATH,
        "//input[@placeholder='Комментарий для курьера']"
    )

    ORDER_BUTTON = (
        By.XPATH,
        "//div[contains(@class, 'Order_Buttons')]//button[text()='Заказать']"
    )

    CONFIRM_BUTTON = (
        By.XPATH,
        "//button[text()='Да']"
    )

    SUCCESS_MESSAGE = (
        By.XPATH,
        "//div[contains(@class, 'Order_ModalHeader')]"
    )

    @staticmethod
    def metro_station(station):
        return (
            By.XPATH,
            f"//div[contains(@class, 'Order_Text') and text()='{station}']"
        )

    @staticmethod
    def rent_period(period):
        return (
            By.XPATH,
            f"//div[contains(@class, 'Dropdown-option') and text()='{period}']"
        )

    @staticmethod
    def color(color):
        return (
            By.ID,
            color
        )