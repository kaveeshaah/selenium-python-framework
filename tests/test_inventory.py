from pages.login_page import LoginPage

def test_sort_low_to_high(driver):
    inventory = LoginPage(driver).login("standard_user", "secret_sauce")
    inventory.sort_by("Price (low to high)")
    prices = inventory.get_prices()
    assert prices == sorted(prices)

def test_cart_badge_updates(driver):
    inventory = LoginPage(driver).login("standard_user", "secret_sauce")
    inventory.add_to_cart("sauce-labs-backpack")
    assert inventory.cart_count() == 1