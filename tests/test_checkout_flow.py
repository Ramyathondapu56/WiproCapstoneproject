import time
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Pages.login_page import LoginPage
from Pages.product_page import ProductPage
from Pages.checkout_page import CheckoutPage
from Pages.confirmation_page import ConfirmationPage
from Pages.Logout_page import LogoutPage
from utilities.excel_reader import get_login_data
from utilities.logger import get_logger
login_data = get_login_data("login_data.xlsx")
class TestCheckoutFlow:
    @pytest.mark.parametrize(
        "username,password,firstname,lastname,address,state,postal",
        login_data
    )
    def test_full_checkout_flow(
        self,
        driver,
        username,
        password,
        firstname,
        lastname,
        address,
        state,
        postal
    ):
        logger = get_logger(username)
        logger.info(f"Starting workflow for user: {username}")
        # LOGIN
        logger.info("Step 1: Login")
        login = LoginPage(driver)
        login.login(username, password)
        logout = LogoutPage(driver)
        assert logout.is_logout_button_visible(), "Login failed"
        logger.info("Login successful")
        time.sleep(2)
        # ADD PRODUCT
        logger.info("Step 2: Add product to cart")
        product = ProductPage(driver)
        product.add_item()
        cart = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.CLASS_NAME, "bag__quantity"))
        )
        assert cart.text == "1", f"Expected cart count 1 but got {cart.text}"
        logger.info("Product successfully added to cart")
        time.sleep(2)
        # CHECKOUT
        logger.info("Step 3: Checkout")
        product.click_checkout()
        checkout = CheckoutPage(driver)
        assert checkout.is_checkout_page_loaded(), "Shipping page did not load"
        logger.info("Shipping page loaded")
        time.sleep(2)
        # SHIPPING DETAILS
        logger.info("Step 4: Fill shipping details")
        checkout.fill_shipping_details(
            firstname,
            lastname,
            address,
            state,
            postal
        )
        logger.info("Shipping details submitted")
        time.sleep(2)
        # Order confirmation
        logger.info("Step 5: Verify order confirmation")
        confirm = ConfirmationPage(driver)
        assert confirm.is_confirmation_page_loaded(), \
            "Order confirmation page not displayed"
        logger.info("Order confirmation verified")
        confirm.download_invoice_pdf()
        logger.info("Invoice downloaded")
        confirm.continue_shopping_click()
        logger.info("Returned to products page")
        time.sleep(2)
        # Logout
        logger.info("Step 6: Logout")
        logout.logout()
        assert login.is_signin_visible(), "Logout failed"
        logger.info(f"Workflow completed successfully for user: {username}")
        time.sleep(2)