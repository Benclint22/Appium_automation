from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class ProductPage(BasePage):
    ADD_TO_CART_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "Add To Cart button")

    def add_to_cart(self):
        self.click(self.ADD_TO_CART_BUTTON)