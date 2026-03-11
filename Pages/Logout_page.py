from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from Pages.base_page import BasePage
class LogoutPage(BasePage):
    logout_btn = (By.XPATH, "//span[text()='Logout']")
    def logout(self):
        try:
            self.logger.info("Attempting to logout")

            self.click(self.logout_btn)

            self.logger.info("Logout successful")
        except Exception as e:
            self.logger.error(f"Logout failed: {str(e)}")
            raise
    def is_logout_button_visible(self):
        try:
            self.wait.until(
                EC.visibility_of_element_located(self.logout_btn)
            )
            return True
        except:
            return False