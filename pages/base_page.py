import allure

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Открыть страницу")
    def open_url(self, url):
        self.driver.get(url)

    @allure.step("Нажать на элемент")
    def click_element(self, locator):
        self.wait.until(
            EC.element_to_be_clickable(locator)
        ).click()

    @allure.step("Ввести текст в поле")
    def send_keys(self, locator, text):
        self.wait.until(
            EC.visibility_of_element_located(locator)
        ).send_keys(text)

    @allure.step("Получить текст элемента")
    def get_text(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        ).text

    @allure.step("Прокрутить страницу до элемента")
    def scroll_to_element(self, locator):
        element = self.wait.until(
            EC.presence_of_element_located(locator)
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView();",
            element
        )

    @allure.step("Получить текущий URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Сохранить текущее окно")
    def get_current_window(self):
        return self.driver.current_window_handle

    @allure.step("Переключиться на новое окно")
    def switch_to_new_window(self, original_window):
        self.wait.until(
            lambda driver: len(driver.window_handles) > 1
        )

        new_window = next(
            window
            for window in self.driver.window_handles
            if window != original_window
        )

        self.driver.switch_to.window(new_window)

    @allure.step("Дождаться загрузки URL")
    def wait_for_url_contains(self, text):
        self.wait.until(
            EC.url_contains(text)
        )

    @allure.step("Проверить наличие текста в текущем URL")
    def is_url_contains(self, text):
        return text in self.driver.current_url