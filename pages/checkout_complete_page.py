from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CheckoutCompletePage(BasePage):

    SUCCESS_MESSAGE = (By.CLASS_NAME, "complete-header")
    BACK_HOME_BUTTON = (By.ID, "back-to-products")

    def get_success_message(self):
        return self.get_text(self.SUCCESS_MESSAGE)\

    def click_back_home(self):
        self.click(self.BACK_HOME_BUTTON)