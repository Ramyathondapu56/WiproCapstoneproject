from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from Pages.base_page import BasePage
class ConfirmationPage(BasePage):
    download_invoice = (By.XPATH, "//a[contains(text(),'Download')]")
    continue_shopping = (By.XPATH, "//button[contains(text(),'Continue Shopping')]")
    back_home = (By.XPATH, "//button[contains(text(),'Back Home')]")
    def download_invoice_pdf(self):
        try:
            self.logger.info("Downloading invoice PDF")
            self.click(self.download_invoice)
        except Exception as e:
            self.logger.error(f"Failed to download invoice: {str(e)}")
            raise
    def continue_shopping_click(self):
        try:
            self.logger.info("Clicking continue shopping")
            self.click(self.continue_shopping)
        except Exception as e:
            self.logger.error(f"Failed to click continue shopping: {str(e)}")
            raise
    def click_back_home(self):
        try:
            self.logger.info("Clicking Back Home button")
            self.click(self.back_home)
        except Exception as e:
            self.logger.error(f"Failed to click Back Home: {str(e)}")
            raise
    def is_confirmation_page_loaded(self):
        try:
            self.wait.until(
                EC.visibility_of_element_located(self.download_invoice)
            )
            return True
        except:
            return False