from operator import index

from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC

class InventoryPage(BasePage):
    #locators
    #Product Display - Verify 6 products displayed
    #Validate product name & prices visible
    #Validated image is loaded

    INVENTORY_ITEMS = (By.CLASS_NAME,"inventory_item")
    PRODUCT_NAMES = (By.CLASS_NAME,"inventory_item_name")
    PRODUCT_PRICE = (By.CLASS_NAME,"inventory_item_price")
    ADD_TO_CART_BUTTONS = (By.XPATH, "//button[contains(text(),'Add to cart')]")
    REMOVE_BUTTONS = (By.XPATH, "//button[contains(text(),'Remove')]")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")

#Page Actions

    def get_product_count(self):
        return len(self.get_elements(self.INVENTORY_ITEMS))

    def get_all_product_names(self):
        elements = self.get_elements(self.PRODUCT_NAMES)
        return [el.text for el in elements]

    def get_all_product_prices(self):
        elements = self.get_elements(self.PRODUCT_PRICE)

        prices = []
        for el in elements:
            price_text = el.text.replace("$","")
            prices.append(float(price_text))
        return prices

    def add_product_by_index(self,index):
        #self.get_elements(self.ADD_TO_CART_BUTTONS)[index].click()
        buttons = self.wait.until(
            EC.presence_of_all_elements_located(self.ADD_TO_CART_BUTTONS)
        )
        buttons[index].click()

    def add_all_products(self):
        for button in self.get_elements(self.ADD_TO_CART_BUTTONS):
            button.click()

    def remove_product_by_index(self,index):
        self.get_elements(self.REMOVE_BUTTONS)[index].click()

    #def get_cart_badge_count(self):
        #try:
          #  return int(self.get_text(self.CART_BADGE))
       # except:
         #   return 0

    def get_cart_badge_count(self):
            badges = self.driver.find_elements(*self.CART_BADGE)

            if len(badges) == 0:
                return 0

            return int(badges[0].text)

    def wait_for_cart_badge(self, count):

            self.wait.until(
                lambda d: len(d.find_elements(*self.CART_BADGE)) > 0
            )

            badge = self.driver.find_element(*self.CART_BADGE)

            self.wait.until(
                lambda d: badge.text == str(count)
            )

    def go_to_cart(self):
        #self.click(self.CART_ICON)

        self.wait.until(
            EC.element_to_be_clickable(self.CART_ICON)
        ).click()

    def sort_products(self,value):
        from selenium.webdriver.support.ui import Select
        dropdown = Select(self.driver.find_element(*self.SORT_DROPDOWN))
        dropdown.select_by_value(value)

    def open_product_details(self,index):
        self.get_elements(self.PRODUCT_NAMES)[index].click()
