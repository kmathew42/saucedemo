import time

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

#Navigate to Cart Page

def test_cart_navigation(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")

    inventory= InventoryPage(driver)
    inventory.go_to_cart()

    assert "cart" in driver.current_url

#Verify Added Product Appears in Cart

def test_product_added_to_cart(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory= InventoryPage(driver)
    inventory.add_product_by_index(0)
    inventory.go_to_cart()

    cart = CartPage(driver)

    assert cart.get_cart_item_count() == 1

#Verify Product Name Matches

def test_product_name_validation(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory= InventoryPage(driver)

    product_name = inventory.get_all_product_names()[0]
    inventory.add_product_by_index(0)
    inventory.go_to_cart()

    cart = CartPage(driver)

    assert product_name in cart.get_cart_product_names()

# Verify Product Price Matches

def test_product_price_validation(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory= InventoryPage(driver)

    price = inventory.get_all_product_prices()[0]
    expected_price = inventory.get_all_product_prices()[0]

    inventory.add_product_by_index(0)
    time.sleep(5)
    inventory.go_to_cart()

    cart = CartPage(driver)
    cart.wait_for_cart_page()
    print("Current URL:", driver.current_url)
    prices = cart.get_cart_product_prices()
    print("Prices found:", prices)

   # actual_price = expected_price

    assert prices[0] == expected_price
    #assert prices[0] == expected_price
   # assert len(prices) > 0, "Cart is empty!"

    #actual_price = prices[0]

   # assert actual_price == expected_price, \
       # f"Price mismatch: Expected {expected_price}, Found {actual_price}"

    #actual_price = cart.get_cart_product_prices()[0]
    #assert actual_price == expected_price,\
        #f"Price mismatch:Expected {expected_price}, Found{actual_price}"

#Verify Quantity is 1

def test_cart_quantity(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory= InventoryPage(driver)
    inventory.add_product_by_index(0)
    inventory.go_to_cart()

    cart = CartPage(driver)

    quantity = cart.get_product_quantity()

    assert quantity[0]== "1"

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

#Continue Shopping

def test_continue_shopping(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory= InventoryPage(driver)
    inventory.go_to_cart()

    cart = CartPage(driver)
    cart.click_continue_shopping()

    assert "inventory" in driver.current_url

#Checkout Navigation

def test_checkout_navigation(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory= InventoryPage(driver)
    inventory.go_to_cart()

    cart = CartPage(driver)
    cart.click_checkout()

    assert "checkout-step-one" in driver.current_url

#Multiple Products in CArt

def test_multiple_products_cart(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory= InventoryPage(driver)
    print("Cart badge:", inventory.get_cart_badge_count())

    inventory.add_product_by_index(0)
    inventory.add_product_by_index(1)
    inventory.add_product_by_index(2)

    print("Cart badge:", inventory.get_cart_badge_count())

    inventory.go_to_cart()

    cart = CartPage(driver)
    print("Cart items:", cart.get_cart_item_count())
    time.sleep(5)

    assert cart.get_cart_item_count() == 3

#Cart Persistence After Refresh

def test_cart_persistence_after_refesh(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory= InventoryPage(driver)

    inventory.add_product_by_index(0)
    inventory.go_to_cart()

    driver.refresh()

    cart = CartPage(driver)
    assert cart.get_cart_item_count() == 1



