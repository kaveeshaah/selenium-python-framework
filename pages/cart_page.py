from selenium.webdriver.common.by import By
from .base_page import BasePage

class CartPage(BasePage):
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT_BTN = (By.ID, "checkout")

    def item_names(self):
        self.find(self.ITEM_NAMES)
        return [e.text for e in self.driver.find_elements(*self.ITEM_NAMES)]

    def checkout(self):
        self.click(self.CHECKOUT_BTN)