import pytest
from pages.login_page import LoginPage

def test_valid_login(driver):
    inventory = LoginPage(driver).login("standard_user", "secret_sauce")
    assert inventory.get_title() == "Products"

@pytest.mark.parametrize("username,password, expected_error", [
    ("standard_user", "wrong_password", "do not match"),
    ("locked_out_user", "secret_sauce", "locked out"),
    ("", "secret_sauce", "Username is required"),
    ("standard_user", "", "Password is required"),
])
def test_invalid_login(driver, username, password, expected_error):
    login_page = LoginPage(driver)
    login_page.login(username, password)
    assert expected_error in login_page.get_error()