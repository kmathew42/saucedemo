from operator import index
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CartPage(BasePage):

    CART_ITEMS= (By.CLASS_NAME,"cart_item")
    ITEM_NAMES= (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICES= (By.CLASS_NAME, "inventory_item_price")
    ITEM_QUANTITY= (By.CLASS_NAME, "cart_quantity")
    REMOVE_BUTTONS=(By.XPATH, "//button[contains(text(),'Remove')]")

    CONTINUE_SHOPPING=(By.ID,"continue-shopping")
    CHECKOUT_BUTTON=(By.ID,"checkout")

    #Page Actions

    def get_cart_item_count(self):
       # return len(self.get_elements(self.CART_ITEMS))
        items = self.driver.find_elements(*self.CART_ITEMS)
        return len(items)


    def get_cart_product_names(self):
        elements= self.get_elements(self.ITEM_NAMES)
        return [e.text for e in elements]

    def wait_for_cart_page(self):
        self.wait.until(EC.url_contains("cart"))

    def get_cart_product_prices(self):
        #elements = self.get_elements(self.ITEM_PRICES)
       # return[float(e.text.replace("$","")) for e in elements]
        self.wait_for_cart_page()

        #elements = self.wait.until(
        #    EC.visibility_of_all_elements_located(self.ITEM_PRICES)
       # )
        elements = self.driver.find_elements(*self.ITEM_PRICES)
        prices= []

        for el in elements:
            price_text = el.text.replace("$", "")
            prices.append(float(price_text))
            print("price_text:", price_text)
        return prices

    def get_product_quantity(self):
        elements = self.get_elements(self.ITEM_QUANTITY)
        return [e.text for e in elements]

    #def remove_product_by_index(self, index):
        #self.get_elements(self.REMOVE_BUTTONS)[index].click()
        buttons = self.get_elements(self.REMOVE_BUTTONS)
        if index >= len(buttons):
            raise IndexError("Remove button index out of range")
        button = buttons[index]
        button.click()

    def remove_product_by_index(self, index):

        buttons = self.wait.until(
           # lambda d: self.get_elements(self.REMOVE_BUTTONS)
            EC.presence_of_all_elements_located(self.REMOVE_BUTTONS)
        )

        buttons[index].click()


    def click_continue_shopping(self):
        self.click(self.CONTINUE_SHOPPING)

    def click_checkout(self):
        self.click(self.CHECKOUT_BUTTON)




