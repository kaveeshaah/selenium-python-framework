from pages.login_page import LoginPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_full_checkout(driver):
    inventory = LoginPage(driver).login("standard_user", "secret_sauce")

    inventory.add_to_cart("sauce-labs-backpack")
    inventory.add_to_cart("sauce-labs-bike-light")
    assert inventory.cart_count() == 2

    inventory.open_cart()
    cart = CartPage(driver)
    assert "Sauce Labs Backpack" in cart.item_names()
    cart.checkout()

    checkout = CheckoutPage(driver)
    checkout.fill_info("Test", "User", "12345")
    checkout.finish()
    assert checkout.confirmation() == "Thank you for your order!"