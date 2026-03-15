import pytest
from pages.login_page import LoginPage

def test_valid_login(driver):
    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")
    assert "inventory" in driver.current_url

@pytest.mark.parametrize("username,password", [
    ("locked_out_user", "secret_sauce"),
    ("invalid_user", "invalid_pass")
])
def test_invalid_login(driver, username, password):
    login = LoginPage(driver)
    login.login(username, password)
    assert "Epic sadface" in login.get_error()
