import allure

from pages.main_page import MainPage


class TestLogos:

    @allure.title(
        "Переход на главную страницу по логотипу Самоката"
    )
    def test_scooter_logo_opens_main_page(self, driver):
        main_page = MainPage(driver)

        main_page.open()
        main_page.click_order_button_top()
        main_page.click_scooter_logo()

        assert main_page.is_main_page_opened()

    @allure.title(
        "Переход на Дзен по логотипу Яндекса"
    )
    def test_yandex_logo_opens_dzen(self, driver):
        main_page = MainPage(driver)

        main_page.open()
        main_page.open_dzen_via_yandex_logo()

        assert main_page.is_dzen_opened()