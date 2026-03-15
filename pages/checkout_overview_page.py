from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC

class CheckoutOverviewPage(BasePage):

    ITEM_TOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    TAX = (By.CLASS_NAME, "summary_tax_label")
    TOTAL_PRICE = (By.CLASS_NAME, "summary_total_label")

    FINISH_BUTTON = (By.ID, "finish")
    CANCEL_BUTTON = (By.ID, "cancel")

    def wait_page(self):
        self.wait.until(EC.url_contains("checkout-step-two"))

    def get_item_total(self):
        self.wait_page()
        element = self.wait.until(
            EC.visibility_of_element_located(self.ITEM_TOTAL)
        )
        return element.text

    def get_tax(self):
        return self.get_text(self.TAX)

    def get_total_price(self):
        return self.get_text(self.TOTAL_PRICE)

    def click_finish(self):
        self.click(self.FINISH_BUTTON)

    def click_cancel(self):
        self.click(self.CANCEL_BUTTON)
