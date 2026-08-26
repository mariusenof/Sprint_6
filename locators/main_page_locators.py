from selenium.webdriver.common.by import By


class MainPageLocators:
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

    FAQ_BLOCK = (
        By.XPATH,
        "//div[text()='Вопросы о важном']"
    )

    @staticmethod
    def question(question_number):
        return (
            By.ID,
            f"accordion__heading-{question_number}"
        )

    @staticmethod
    def answer(question_number):
        return (
            By.ID,
            f"accordion__panel-{question_number}"
        )