from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class CartPage(BasePage):
    PROCEED_TO_CHECKOUT_BTN = (AppiumBy.ACCESSIBILITY_ID, "Proceed To Checkout button")

    def proceed_to_checkout(self):
        self.click(self.PROCEED_TO_CHECKOUT_BTN)
