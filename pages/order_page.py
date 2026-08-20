import allure

from selenium.webdriver.common.keys import Keys

from locators.order_page_locators import OrderPageLocators
from pages.base_page import BasePage


class OrderPage(BasePage):

    @allure.step("Ввести имя")
    def set_name(self, name):
        self.send_keys(
            OrderPageLocators.NAME_INPUT,
            name
        )

    @allure.step("Ввести фамилию")
    def set_surname(self, surname):
        self.send_keys(
            OrderPageLocators.SURNAME_INPUT,
            surname
        )

    @allure.step("Ввести адрес")
    def set_address(self, address):
        self.send_keys(
            OrderPageLocators.ADDRESS_INPUT,
            address
        )

    @allure.step("Выбрать станцию метро {station}")
    def select_metro(self, station):
        self.send_keys(
            OrderPageLocators.METRO_INPUT,
            station
        )

        self.click_element(
            OrderPageLocators.metro_station(station)
        )

    @allure.step("Ввести номер телефона")
    def set_phone(self, phone):
        self.send_keys(
            OrderPageLocators.PHONE_INPUT,
            phone
        )

    @allure.step("Нажать кнопку «Далее»")
    def click_next(self):
        self.click_element(
            OrderPageLocators.NEXT_BUTTON
        )

    @allure.step("Заполнить первую часть формы заказа")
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

    @allure.step("Указать дату доставки {date}")
    def set_date(self, date):
        self.send_keys(
            OrderPageLocators.DATE_INPUT,
            date
        )

        self.send_keys(
            OrderPageLocators.DATE_INPUT,
            Keys.ENTER
        )

    @allure.step("Выбрать срок аренды {period}")
    def select_rent_period(self, period):
        self.click_element(
            OrderPageLocators.RENT_PERIOD
        )

        self.click_element(
            OrderPageLocators.rent_period(period)
        )

    @allure.step("Выбрать цвет самоката {color}")
    def select_color(self, color):
        self.click_element(
            OrderPageLocators.color(color)
        )

    @allure.step("Ввести комментарий курьеру")
    def set_comment(self, comment):
        self.send_keys(
            OrderPageLocators.COMMENT_INPUT,
            comment
        )

    @allure.step("Заполнить вторую часть формы заказа")
    def fill_second_order_form(
        self,
        date,
        rent_period,
        color,
        comment
    ):
        self.set_date(date)
        self.select_rent_period(rent_period)
        self.select_color(color)
        self.set_comment(comment)

    @allure.step("Нажать кнопку «Заказать» в форме")
    def click_order(self):
        self.click_element(
            OrderPageLocators.ORDER_BUTTON
        )

    @allure.step("Подтвердить заказ")
    def click_confirm(self):
        self.click_element(
            OrderPageLocators.CONFIRM_BUTTON
        )

    @allure.step("Получить сообщение об успешном заказе")
    def get_success_message(self):
        return self.get_text(
            OrderPageLocators.SUCCESS_MESSAGE
        )

    @allure.step("Оформить заказ")
    def create_order(self, order_data):
        self.fill_first_order_form(
            order_data["name"],
            order_data["surname"],
            order_data["address"],
            order_data["metro"],
            order_data["phone"]
        )

        self.fill_second_order_form(
            order_data["date"],
            order_data["rent_period"],
            order_data["color"],
            order_data["comment"]
        )

        self.click_order()
        self.click_confirm()