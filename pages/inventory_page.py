from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class InventoryPage:
    """Page Object сторінки зі списком товарів (Products)."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        # Локатори винесено в атрибути класу
        self.title = (By.CSS_SELECTOR, ".title")
        self.product_items = (By.CSS_SELECTOR, ".inventory_item")
        self.backpack_add_btn = (By.ID, "add-to-cart-sauce-labs-backpack")
        self.cart_badge = (By.CSS_SELECTOR, ".shopping_cart_badge")
        self.cart_link = (By.CSS_SELECTOR, ".shopping_cart_link")

    def get_title_text(self):
        return self.wait.until(EC.visibility_of_element_located(self.title)).text

    def get_products_count(self):
        self.wait.until(EC.visibility_of_element_located(self.title))
        return len(self.driver.find_elements(*self.product_items))

    def add_backpack_to_cart(self):
        self.driver.find_element(*self.backpack_add_btn).click()

    def get_cart_badge_count(self):
        """Повертає число на значку кошика (0, якщо значок відсутній)."""
        badges = self.driver.find_elements(*self.cart_badge)
        return int(badges[0].text) if badges else 0

    def open_cart(self):
        self.driver.find_element(*self.cart_link).click()
