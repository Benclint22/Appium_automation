import time
from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class CatalogPage(BasePage):
    MENU_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "open menu")
    LOGIN_MENU_ITEM = (AppiumBy.XPATH, '//*[@content-desc="menu item log in" or @text="Log In"]')
    PRODUCTS_HEADER = (AppiumBy.XPATH, '//*[@text="Products"]')
    BACKPACK_ITEM = (AppiumBy.XPATH, '//*[@text="Sauce Labs Backpack"]')
    CART_BADGE = (AppiumBy.ACCESSIBILITY_ID, "cart badge")
    CART_BADGE_TEXT = (AppiumBy.XPATH, '//*[@content-desc="cart badge"]//android.widget.TextView')

    def is_loaded(self) -> bool:
        return self.is_visible(self.PRODUCTS_HEADER)

    def open_login_screen(self):
        self.click(self.MENU_BUTTON)
        time.sleep(0.6)  # Allow React Native drawer slide animation to settle
        self.click(self.LOGIN_MENU_ITEM)

    def select_backpack(self):
        self.click(self.BACKPACK_ITEM)

    def get_cart_count_text(self) -> str:
        return self.get_text(self.CART_BADGE_TEXT)

    def open_cart(self):
        self.click(self.CART_BADGE)
