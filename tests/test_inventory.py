import time

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

# Verify Inventory Page loads Successfully

def test_inventory_page_load(driver):
    LoginPage(driver).login("standard_user","secret_sauce")
    assert "inventory" in driver.current_url

# Verify Product Count
def test_verify_inventory_count(driver):
    LoginPage(driver).login("standard_user","secret_sauce")
    inventory = InventoryPage(driver)

    assert inventory.get_product_count() == 6

# Validate Product Names Visible

def test_verify_product_names_visible(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory = InventoryPage(driver)

    names = inventory.get_all_product_names()
    assert len(names) == 6
    assert all(name.strip()!="" for name in names)

# Validate Product Prices are valid numbers

def test_verify_product_prices(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory = InventoryPage(driver)

    prices = inventory.get_all_product_prices()
    assert len(prices) == 6
    assert all(price > 0 for price in prices)

#Add Single Product to Cart

def test_add_single_product(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory = InventoryPage(driver)

    inventory.add_product_by_index(0)
    assert inventory.get_cart_badge_count() == 1

#Add multiple Products

def test_add_multiple_products(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory = InventoryPage(driver)

    inventory.add_product_by_index(0)
    inventory.add_product_by_index(1)
    inventory.add_product_by_index(2)

    assert inventory.get_cart_badge_count() == 3

# Add all products

def test_add_all_products(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory = InventoryPage(driver)

    inventory.add_all_products()
    assert inventory.get_cart_badge_count() == 6

#Remove Products from Cart

def test_remove_product(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory = InventoryPage(driver)

    inventory.add_product_by_index(0)
    inventory.remove_product_by_index(0)

    assert inventory.get_cart_badge_count() == 0

#Test Remove All products

def test_remove_all_products(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory = InventoryPage(driver)

    inventory.add_all_products()

    for i in range(6):
        inventory.remove_product_by_index(0)
    assert inventory.get_cart_badge_count() == 0

#Test cart Badge Updates Dynamically

def test_cart_badge_updates(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory = InventoryPage(driver)

    inventory.add_product_by_index(0)
    assert inventory.get_cart_badge_count() == 1

    inventory.add_product_by_index(1)
    assert inventory.get_cart_badge_count() == 2

#Test Sort Name A-Z

def test_sort_name_ascending(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory = InventoryPage(driver)

    inventory.sort_products("az")
    names=inventory.get_all_product_names()

    assert names==sorted(names)

#Test Sort Name Z-A
def test_sort_name_descending(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory = InventoryPage(driver)

    inventory.sort_products("za")
    names = inventory.get_all_product_names()

    assert names == sorted(names,reverse=True)

#Test Sort Price Low -- High
def test_sort_price_low_to_high(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory = InventoryPage(driver)

    inventory.sort_products("lohi")
    prices = inventory.get_all_product_prices()
    time.sleep(3)
    assert prices == sorted(prices)


# Test Sort Price High -- Low
def test_sort_price_high_to_low(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory = InventoryPage(driver)

    #inventory.sort_products("hilo")

    # Fetch prices from UI
   # prices = inventory.get_all_product_prices()

    # Convert UI prices to float if needed
    #prices = [float(price) for price in prices]

    # Validate sorting
    #assert prices == sorted(prices, reverse=True)

    inventory.sort_products("hilo")
    prices = inventory.get_all_product_prices()
    time.sleep(5)
    assert prices == sorted(prices,reverse=True)

#Test Navigate to pRoduct Details page
def test_navigate_to_product_details(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory = InventoryPage(driver)

    inventory.open_product_details(0)
    assert "inventory-item" in driver.current_url

#Test Refresh Page retains Cart State
def test_refresh_retains_cart_state(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory = InventoryPage(driver)

    inventory.add_product_by_index(0)
    driver.refresh()

    assert inventory.get_cart_badge_count() == 1

#Test Varify Cart Icon Navigation
def test_cart_navigation(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory = InventoryPage(driver)

    inventory.go_to_cart()
    assert "cart" in driver.current_url

# Test Varify Add Button changes to Remove
def test_add_button_changes_to_remove(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory = InventoryPage(driver)

    inventory.add_product_by_index(0)
    remove_buttons = inventory.get_elements(inventory.REMOVE_BUTTONS)
    assert len(remove_buttons) >= 1

#Test No Duplicate Add is possible
def test_no_duplicate_add(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory = InventoryPage(driver)

    inventory.add_product_by_index(0)

    assert inventory.get_cart_badge_count() == 1

#Test Validate Inventory Page Performance(Basic Timeing)

def test_inventory_load_preformance(driver):
    start=time.time()
    LoginPage(driver).login("standard_user", "secret_sauce")
    end=time.time()

    assert (end-start)<5






