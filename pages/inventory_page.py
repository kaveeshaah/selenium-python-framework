from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from .base_page import BasePage


class InventoryPage(BasePage):
    TITLE = (By.CLASS_NAME, "title")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    SORT = (By.CLASS_NAME, "product_sort_container")
    PRICES = (By.CLASS_NAME, "inventory_item_price")

    def get_title(self):
        return self.text_of(self.TITLE)

    def add_to_cart(self, product_id):
        self.click((By.ID, f"add-to-cart-{product_id}"))

    def cart_count(self):
        return int(self.text_of(self.CART_BADGE))

    def sort_by(self, visible_text):
        Select(self.find(self.SORT)).select_by_visible_text(visible_text)

    def get_prices(self):
        self.find(self.PRICES)
        elements = self.driver.find_elements(*self.PRICES)
        return [float(e.text.replace("$", "")) for e in elements]

    def open_cart(self):
        self.click(self.CART_LINK)