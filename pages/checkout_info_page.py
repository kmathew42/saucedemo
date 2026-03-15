from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC

class CheckoutInfoPage(BasePage):
    FIRST_NAME = (By.ID,"first-name")
    LAST_NAME = (By.ID,"last-name")
    POSTAL_CODE = (By.ID,"postal-code")

    CONTINUE_BUTTON = (By.ID,"continue")
    CANCEL_BUTTON = (By.ID,"cancel")

    ERROR_MESSAGE = (By.CSS_SELECTOR, "h3[data-test ='error']")

    def enter_first_name(self,first):
        self.driver.find_element(*self.FIRST_NAME).send_keys(first)

    def enter_last_name(self,last):
        self.driver.find_element(*self.LAST_NAME).send_keys(last)

    def enter_postal_code(self,zip_code):
        self.driver.find_element(*self.POSTAL_CODE).send_keys(zip_code)

    def click_continue(self):
        self.click(self.CONTINUE_BUTTON)

    def click_cancel(self):
        self.click(self.CANCEL_BUTTON)

    def fill_checkout_form(self,first,last,zip_code):
        self.enter_first_name(first)
        self.enter_last_name(last)
        self.enter_postal_code(zip_code)
        self.click_continue()

    def get_error_message(self):
        error = self.wait.until(
            EC.visibility_of_element_located(self.ERROR_MESSAGE)
        )
        return error.text
        #return self.get_text(self.ERROR_MESSAGE)
