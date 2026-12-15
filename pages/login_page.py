from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from .inventory_page import InventoryPage

class LoginPage(BasePage):
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.ID, "login-button")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def login(self, username, password):
        self.send_keys(self.USERNAME, username)
        self.send_keys(self.PASSWORD, password)
        self.click(self.LOGIN_BTN)
        return InventoryPage(self.driver)

    def get_error(self):
        return self.text_of(self.ERROR)