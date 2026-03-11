from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from Pages.base_page import BasePage
class CheckoutPage(BasePage):
    first_name = (By.ID, "firstNameInput")
    last_name = (By.ID, "lastNameInput")
    address = (By.ID, "addressLine1Input")
    province = (By.ID, "provinceInput")
    postal_code = (By.ID, "postCodeInput")
    submit_btn = (By.ID, "checkout-shipping-continue")
    def fill_shipping_details(self, firstname, lastname, address, state, postal):
        try:
            self.logger.info("Filling shipping details")
            self.send_keys(self.first_name, firstname)
            self.send_keys(self.last_name, lastname)
            self.send_keys(self.address, address)
            self.send_keys(self.province, state)
            self.send_keys(self.postal_code, postal)
            self.logger.info("Submitting shipping details")
            self.click(self.submit_btn)
        except Exception as e:
            self.logger.error(f"Failed to fill shipping details: {str(e)}")
            raise
    def is_checkout_page_loaded(self):
        try:
            self.wait.until(
                EC.visibility_of_element_located(self.first_name)
            )
            return True
        except:
            return False