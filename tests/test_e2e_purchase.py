from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_info_page import CheckoutInfoPage
from pages.checkout_overview_page import CheckoutOverviewPage
from pages.checkout_complete_page import CheckoutCompletePage
from selenium.webdriver.common.by import By

#E2E1 - Successful purchase with single Product

def test_e2e_single_product_purchase(driver):
    LoginPage(driver).login("standard_user","secret_sauce")

    #Assert login success
    assert "inventory" in driver.current_url

    inventory = InventoryPage(driver)
    assert inventory.get_product_count()== 6

    inventory.add_product_by_index(0)
    inventory.go_to_cart()

    cart = CartPage(driver)

    assert "cart" in driver.current_url
    assert cart.get_cart_item_count() == 1
    cart.click_checkout()

    assert "checkout-step-one" in driver.current_url
    checkout = CheckoutInfoPage(driver)
    checkout.fill_checkout_form("Rajesh", "QA", "121212")

    assert "checkout-step-two" in driver.current_url
    overview = CheckoutOverviewPage(driver)
    overview.click_finish()


    complete = CheckoutCompletePage(driver)
    assert "checkout-complete" in driver.current_url

    assert "Thank you for your order!" in complete.get_success_message()

#E2E2 - Successfull purchase of multiple products

def test_e2e_multiple_product_purchase(driver):
    LoginPage(driver).login("standard_user","secret_sauce")

    #Assert login success
    assert "inventory" in driver.current_url

    inventory = InventoryPage(driver)
    assert inventory.get_product_count()== 6

    inventory.add_product_by_index(0)
    inventory.add_product_by_index(1)
    inventory.add_product_by_index(2)
    inventory.go_to_cart()

    cart = CartPage(driver)

    assert "cart" in driver.current_url
    assert cart.get_cart_item_count() == 3

    cart.click_checkout()

    assert "checkout-step-one" in driver.current_url
    checkout = CheckoutInfoPage(driver)
    checkout.fill_checkout_form("Rajesh", "QA", "121212")

    assert "checkout-step-two" in driver.current_url
    overview = CheckoutOverviewPage(driver)
    overview.click_finish()


    complete = CheckoutCompletePage(driver)
    assert "checkout-complete" in driver.current_url

    assert "Thank you for your order!" in complete.get_success_message()

# Remove product from cart

def test_remove_product_from_cart(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory= InventoryPage(driver)
    inventory.add_product_by_index(0)
    inventory.wait_for_cart_badge(1)
    inventory.go_to_cart()

    cart = CartPage(driver)
    assert cart.get_cart_item_count() == 1
    cart.remove_product_by_index(0)

    count = cart.get_cart_item_count()
    cart.wait.until(
    lambda d: cart.get_cart_item_count() == 0
    )
    driver.quit()

#Cart Persistence After Refresh

def test_cart_persistence_after_refesh(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory= InventoryPage(driver)

    inventory.add_product_by_index(0)
    inventory.go_to_cart()

    driver.refresh()

    cart = CartPage(driver)
    assert cart.get_cart_item_count() == 1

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

#E2E6 - Validate total price calculation

def test_total_price_calculation(driver):
    LoginPage(driver).login("standard_user","secret_sauce")

    #Assert login success
    assert "inventory" in driver.current_url

    inventory = InventoryPage(driver)
    assert inventory.get_product_count()== 6

    inventory.add_product_by_index(0)
    inventory.add_product_by_index(1)

    #assert cart badge
    assert inventory.get_cart_badge_count() == 2

    inventory.go_to_cart()

    cart = CartPage(driver)
    assert "cart" in driver.current_url
    assert cart.get_cart_item_count() == 2


