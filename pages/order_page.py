from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class OrderPage:


    NAME_INPUT = (By.XPATH, "//input[@placeholder='* Имя']")
    SURNAME_INPUT = (By.XPATH, "//input[@placeholder='* Фамилия']")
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

    BLACK_COLOR = (
        By.ID,
        "black"
    )

    GREY_COLOR = (
        By.ID,
        "grey"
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

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)


    def set_name(self, name):
        self.driver.find_element(
            *self.NAME_INPUT
        ).send_keys(name)

    def set_surname(self, surname):
        self.driver.find_element(
            *self.SURNAME_INPUT
        ).send_keys(surname)

    def set_address(self, address):
        self.driver.find_element(
            *self.ADDRESS_INPUT
        ).send_keys(address)

    def select_metro(self, station):
        metro_input = self.driver.find_element(
            *self.METRO_INPUT
        )
        metro_input.send_keys(station)

        station_option = self.wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    f"//div[contains(@class, 'Order_Text') and text()='{station}']"
                )
            )
        )

        station_option.click()

    def set_phone(self, phone):
        self.driver.find_element(
            *self.PHONE_INPUT
        ).send_keys(phone)

    def click_next(self):
        self.wait.until(
            EC.element_to_be_clickable(
                self.NEXT_BUTTON
            )
        ).click()

    def fill_first_order_form(
        self,
        name,
        surname,
        address,
        metro,
        phone
    ):
        self.set_name(name)
        self.set_surname(surname)
        self.set_address(address)
        self.select_metro(metro)
        self.set_phone(phone)
        self.click_next()


    def set_date(self, date):
        date_input = self.wait.until(
            EC.visibility_of_element_located(
                self.DATE_INPUT
            )
        )

        date_input.send_keys(date)
        date_input.send_keys(Keys.ENTER)

    def select_rent_period(self, period):
        self.wait.until(
            EC.element_to_be_clickable(
                self.RENT_PERIOD
            )
        ).click()

        option = self.wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    f"//div[contains(@class, 'Dropdown-option') and text()='{period}']"
                )
            )
        )

        option.click()

    def select_color(self, color):
        if color == "black":
            self.driver.find_element(
                *self.BLACK_COLOR
            ).click()

        elif color == "grey":
            self.driver.find_element(
                *self.GREY_COLOR
            ).click()

    def set_comment(self, comment):
        self.driver.find_element(
            *self.COMMENT_INPUT
        ).send_keys(comment)

    def click_order(self):
        self.wait.until(
            EC.element_to_be_clickable(
                self.ORDER_BUTTON
            )
        ).click()

    def click_confirm(self):
        self.wait.until(
            EC.element_to_be_clickable(
                self.CONFIRM_BUTTON
            )
        ).click()

    def get_success_message(self):
        return self.wait.until(
            EC.visibility_of_element_located(
                self.SUCCESS_MESSAGE
            )
        ).text