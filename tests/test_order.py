import pytest
import allure

from pages.main_page import MainPage
from pages.order_page import OrderPage
from data import ORDER_DATA_1, ORDER_DATA_2


ORDER_CASES = [
    (ORDER_DATA_1, "top"),
    (ORDER_DATA_2, "bottom"),
]


class TestOrder:

    @allure.title("Успешное оформление заказа самоката")
    @pytest.mark.parametrize(
        "order_data, order_button",
        ORDER_CASES
    )
    def test_create_order_successfully(
        self,
        driver,
        order_data,
        order_button
    ):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        main_page.open()

        if order_button == "top":
            main_page.click_order_button_top()
        else:
            main_page.click_order_button_bottom()

        order_page.fill_first_order_form(
            order_data["name"],
            order_data["surname"],
            order_data["address"],
            order_data["metro"],
            order_data["phone"]
        )

        order_page.set_date(order_data["date"])
        order_page.select_rent_period(
            order_data["rent_period"]
        )
        order_page.select_color(
            order_data["color"]
        )
        order_page.set_comment(
            order_data["comment"]
        )

        order_page.click_order()
        order_page.click_confirm()

        success_message = order_page.get_success_message()

        assert "Заказ оформлен" in success_message