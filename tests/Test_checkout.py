from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_info_page import CheckoutInfoPage
from pages.checkout_overview_page import CheckoutOverviewPage
from pages.checkout_complete_page import CheckoutCompletePage
from selenium.webdriver.common.by import By

#Successful Checkout

def test_successful_checkout(driver):

    LoginPage(driver).login("standard_user","secret_sauce")

    inventory = InventoryPage(driver)
    inventory.add_product_by_index(0)
    inventory.go_to_cart()

    cart = CartPage(driver)
    cart.click_checkout()

    checkout_info = CheckoutInfoPage(driver)
    checkout_info.fill_checkout_form("Rajesh", "V", "11111")

    overview = CheckoutOverviewPage(driver)
    overview.click_finish()

    complete = CheckoutCompletePage(driver)

    assert "Thank you for your order!" in complete.get_success_message()

#Misssing First Name

def test_checkout_missing_firstname(driver):
    LoginPage(driver).login("standard_user","secret_sauce")

    inventory = InventoryPage(driver)
    inventory.add_product_by_index(0)
    inventory.go_to_cart()

    cart = CartPage(driver)
    cart.click_checkout()

    checkout = CheckoutInfoPage(driver)
    checkout.fill_checkout_form("", "V", "11111")

    #checkout.enter_last_name("QA")
    #checkout.enter_postal_code("11111")
    checkout.click_continue()
    error = checkout.get_error_message()

    assert error == "Error: First Name is required"

#Misssing Last name

def test_checkout_missing_lastname(driver):
    LoginPage(driver).login("standard_user","secret_sauce")

    inventory = InventoryPage(driver)
    inventory.add_product_by_index(0)
    inventory.go_to_cart()

    cart = CartPage(driver)
    cart.click_checkout()

    checkout = CheckoutInfoPage(driver)
    checkout.fill_checkout_form("fgbv", "", "11111")

    #checkout.enter_last_name("QA")
    #checkout.enter_postal_code("11111")
    checkout.click_continue()
    error = checkout.get_error_message()

    assert error == "Error: Last Name is required"

#Missing Postal Code

def test_checkout_missing_postalcode(driver):
    LoginPage(driver).login("standard_user","secret_sauce")

    inventory = InventoryPage(driver)
    inventory.add_product_by_index(0)
    inventory.go_to_cart()

    cart = CartPage(driver)
    cart.click_checkout()

    checkout = CheckoutInfoPage(driver)


    checkout.enter_first_name("QA)")
    checkout.enter_last_name("V")
    checkout.click_continue()
    error = checkout.get_error_message()

    assert error == "Error: Postal Code is required"

#Cancel Checkout

def test_cancel_checkout(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    inventory.add_product_by_index(0)
    inventory.go_to_cart()

    cart = CartPage(driver)
    cart.click_checkout()

    checkout = CheckoutInfoPage(driver)
    checkout.click_cancel()

    assert "cart.html" in driver.current_url

#Verify Order Overview

def test_checkout_overview(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    inventory.add_product_by_index(0)
    inventory.go_to_cart()

    cart = CartPage(driver)
    cart.click_checkout()

    checkout = CheckoutInfoPage(driver)
    checkout.fill_checkout_form("Rajesh", "V", "11111")

    overview = CheckoutOverviewPage(driver)

    assert "Item total" in overview.get_item_total()