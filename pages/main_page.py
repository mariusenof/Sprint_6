from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data import BASE_URL


class MainPage:
    ORDER_BUTTON_TOP = (
        By.XPATH,
        "//div[contains(@class, 'Header_Nav')]//button[text()='Заказать']"
    )

    ORDER_BUTTON_BOTTOM = (
        By.XPATH,
        "//button[contains(@class, 'Button_UltraBig') and text()='Заказать']"
    )

    SCOOTER_LOGO = (
        By.XPATH,
        "//a[contains(@class, 'Header_LogoScooter')]"
    )

    YANDEX_LOGO = (
        By.XPATH,
        "//a[contains(@class, 'Header_LogoYandex')]"
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get(BASE_URL)


    def scroll_to_faq(self):
        faq = self.driver.find_element(
            By.XPATH,
            "//div[text()='Вопросы о важном']"
        )
        self.driver.execute_script(
            "arguments[0].scrollIntoView();",
            faq
        )

    def click_question(self, question_number):
        question = self.wait.until(
            EC.element_to_be_clickable(
                (
                    By.ID,
                    f"accordion__heading-{question_number}"
                )
            )
        )
        question.click()

    def get_answer_text(self, question_number):
        answer = self.wait.until(
            EC.visibility_of_element_located(
                (
                    By.ID,
                    f"accordion__panel-{question_number}"
                )
            )
        )
        return answer.text


    def click_order_button_top(self):
        self.wait.until(
            EC.element_to_be_clickable(
                self.ORDER_BUTTON_TOP
            )
        ).click()

    def click_order_button_bottom(self):
        button = self.driver.find_element(
            *self.ORDER_BUTTON_BOTTOM
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView();",
            button
        )

        self.wait.until(
            EC.element_to_be_clickable(
                self.ORDER_BUTTON_BOTTOM
            )
        ).click()


    def click_scooter_logo(self):
        self.wait.until(
            EC.element_to_be_clickable(
                self.SCOOTER_LOGO
            )
        ).click()

    def click_yandex_logo(self):
        self.wait.until(
            EC.element_to_be_clickable(
                self.YANDEX_LOGO
            )
        ).click()