from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from Pages.base_page import BasePage
class LoginPage(BasePage):
    sign_in = (By.ID, "signin")
    username_dropdown = (By.ID, "username")
    password_dropdown = (By.ID, "password")
    login_btn = (By.ID, "login-btn")
    def login(self, username, password):
        try:
            self.logger.info("Starting login process")
            self.click(self.sign_in)
            self.click(self.username_dropdown)
            user_option = (By.XPATH, f"//div[text()='{username}']")
            self.wait.until(EC.element_to_be_clickable(user_option)).click()
            self.click(self.password_dropdown)
            pass_option = (By.XPATH, f"//div[text()='{password}']")
            self.wait.until(EC.element_to_be_clickable(pass_option)).click()
            self.click(self.login_btn)
        except Exception as e:
            self.logger.error(f"Login failed: {str(e)}")
            raise
    def is_signin_visible(self):
        try:
            self.wait.until(
                EC.visibility_of_element_located(self.sign_in)
            )
            return True
        except:
            return False
