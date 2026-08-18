import allure

from selenium.webdriver.support.ui import WebDriverWait

from pages.main_page import MainPage
from data import BASE_URL


class TestLogos:

    @allure.title("Переход на главную страницу по логотипу Самоката")
    def test_scooter_logo_opens_main_page(self, driver):
        main_page = MainPage(driver)

        main_page.open()
        main_page.click_order_button_top()
        main_page.click_scooter_logo()

        assert driver.current_url == BASE_URL

    @allure.title("Переход на Дзен по логотипу Яндекса")
    def test_yandex_logo_opens_dzen(self, driver):
        main_page = MainPage(driver)

        main_page.open()

        original_window = driver.current_window_handle

        main_page.click_yandex_logo()

        WebDriverWait(driver, 10).until(
            lambda d: len(d.window_handles) == 2
        )

        new_window = [
            window
            for window in driver.window_handles
            if window != original_window
        ][0]

        driver.switch_to.window(new_window)

        WebDriverWait(driver, 10).until(
            lambda d: d.current_url != "about:blank"
        )

        assert "dzen.ru" in driver.current_url