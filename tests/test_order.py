import allure

from data import ORDER_DATA_1, ORDER_DATA_2
from pages.main_page import MainPage
from pages.order_page import OrderPage


class TestOrder:

    @allure.title(
        "Успешное оформление заказа через верхнюю кнопку «Заказать»"
    )
    def test_create_order_from_top_button(
        self,
        driver
    ):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        main_page.open()
        main_page.click_order_button_top()

        order_page.create_order(ORDER_DATA_1)

        assert (
            "Заказ оформлен"
            in order_page.get_success_message()
        )

    @allure.title(
        "Успешное оформление заказа через нижнюю кнопку «Заказать»"
    )
    def test_create_order_from_bottom_button(
        self,
        driver
    ):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        main_page.open()
        main_page.click_order_button_bottom()

        order_page.create_order(ORDER_DATA_2)

        assert (
            "Заказ оформлен"
            in order_page.get_success_message()
        )