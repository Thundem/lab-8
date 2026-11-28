from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CartPage:
    """Page Object сторінки кошика."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        # Локатори винесено в атрибути класу
        self.cart_items = (By.CSS_SELECTOR, ".cart_item")
        self.item_names = (By.CSS_SELECTOR, ".inventory_item_name")

    def get_item_names(self):
        self.wait.until(EC.url_contains("cart.html"))
        return [el.text for el in self.driver.find_elements(*self.item_names)]
