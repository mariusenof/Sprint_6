import allure

from data import BASE_URL
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):

    @allure.step("Открыть главную страницу")
    def open(self):
        self.open_url(BASE_URL)

    @allure.step("Прокрутить страницу до блока «Вопросы о важном»")
    def scroll_to_faq(self):
        self.scroll_to_element(
            MainPageLocators.FAQ_BLOCK
        )

    @allure.step("Открыть вопрос FAQ №{question_number}")
    def click_question(self, question_number):
        self.click_element(
            MainPageLocators.question(question_number)
        )

    @allure.step("Получить ответ на вопрос FAQ №{question_number}")
    def get_answer_text(self, question_number):
        return self.get_text(
            MainPageLocators.answer(question_number)
        )

    @allure.step("Нажать верхнюю кнопку «Заказать»")
    def click_order_button_top(self):
        self.click_element(
            MainPageLocators.ORDER_BUTTON_TOP
        )

    @allure.step("Нажать нижнюю кнопку «Заказать»")
    def click_order_button_bottom(self):
        self.scroll_to_element(
            MainPageLocators.ORDER_BUTTON_BOTTOM
        )

        self.click_element(
            MainPageLocators.ORDER_BUTTON_BOTTOM
        )

    @allure.step("Нажать на логотип Самоката")
    def click_scooter_logo(self):
        self.click_element(
            MainPageLocators.SCOOTER_LOGO
        )

    @allure.step("Нажать на логотип Яндекса")
    def click_yandex_logo(self):
        self.click_element(
            MainPageLocators.YANDEX_LOGO
        )

    @allure.step("Проверить, что открыта главная страница Самоката")
    def is_main_page_opened(self):
        return self.get_current_url() == BASE_URL

    @allure.step("Открыть Дзен через логотип Яндекса")
    def open_dzen_via_yandex_logo(self):
        original_window = self.get_current_window()

        self.click_yandex_logo()
        self.switch_to_new_window(original_window)
        self.wait_for_url_contains("dzen.ru")

    @allure.step("Проверить, что открыт Дзен")
    def is_dzen_opened(self):
        return self.is_url_contains("dzen.ru")