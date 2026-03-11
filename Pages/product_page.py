from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from Pages.base_page import BasePage
class ProductPage(BasePage):
    add_product = (By.CSS_SELECTOR, ".shelf-item__buy-btn")
    # checkout button inside cart drawer
    checkout_btn = (By.XPATH, "//div[@class='buy-btn']")
    def add_item(self):
        try:
            self.logger.info("Adding product to cart")
            # wait until product buttons appear
            self.wait.until(
                EC.presence_of_all_elements_located(self.add_product)
            )
            buttons = self.driver.find_elements(*self.add_product)
            if not buttons:
                raise Exception("No products found to add to cart")
            buttons[0].click()
            self.logger.info("Product added to cart")
        except Exception as e:
            self.logger.error(f"Failed to add product: {str(e)}")
            raise
    def click_checkout(self):
        try:
            self.logger.info("Clicking checkout button")

            checkout = self.wait.until(
                EC.element_to_be_clickable(self.checkout_btn)
            )
            # using JS click because cart drawer sometimes blocks normal click
            self.driver.execute_script("arguments[0].click();", checkout)
            self.logger.info("Checkout button clicked")
        except Exception as e:
            self.logger.error(f"Failed to click checkout: {str(e)}")
            raise