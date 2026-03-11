from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utilities.logger import get_logger
class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
        self.logger = get_logger()
    def click(self, locator):
        try:
            self.logger.info(f"Clicking element {locator}")

            element = self.wait.until(
                EC.element_to_be_clickable(locator)
            )

            element.click()
        except Exception as e:
            self.logger.error(f"Unable to click element {locator}: {str(e)}")
            raise
    def send_keys(self, locator, text):
        try:
            self.logger.info(f"Typing '{text}' in {locator}")

            element = self.wait.until(
                EC.visibility_of_element_located(locator)
            )
            element.clear()
            element.send_keys(text)
        except Exception as e:
            self.logger.error(f"Unable to type in element {locator}: {str(e)}")
            raise