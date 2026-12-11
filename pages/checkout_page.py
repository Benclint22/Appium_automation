from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    FULL_NAME_INPUT = (AppiumBy.ACCESSIBILITY_ID, "Full Name* input field")
    ADDRESS_LINE1_INPUT = (AppiumBy.ACCESSIBILITY_ID, "Address Line 1* input field")
    CITY_INPUT = (AppiumBy.ACCESSIBILITY_ID, "City* input field")
    ZIP_CODE_INPUT = (AppiumBy.ACCESSIBILITY_ID, "Zip Code* input field")
    COUNTRY_INPUT = (AppiumBy.ACCESSIBILITY_ID, "Country* input field")
    TO_PAYMENT_BTN = (AppiumBy.ACCESSIBILITY_ID, "To Payment button")

    CARD_NAME_INPUT = (AppiumBy.ACCESSIBILITY_ID, "Full Name* input field")
    CARD_NUMBER_INPUT = (AppiumBy.ACCESSIBILITY_ID, "Card Number* input field")
    EXPIRATION_INPUT = (AppiumBy.ACCESSIBILITY_ID, "Expiration Date* input field")
    SECURITY_CODE_INPUT = (AppiumBy.ACCESSIBILITY_ID, "Security Code* input field")
    REVIEW_ORDER_BTN = (AppiumBy.ACCESSIBILITY_ID, "Review Order button")

    PLACE_ORDER_BTN = (AppiumBy.ACCESSIBILITY_ID, "Place Order button")
    CHECKOUT_COMPLETE_BANNER = (AppiumBy.XPATH, '//*[@text="Checkout Complete"]')

    def fill_shipping_and_continue(self, full_name, address, city, zip_code, country):
        self.type_text(self.FULL_NAME_INPUT, full_name)
        self.type_text(self.ADDRESS_LINE1_INPUT, address)
        self.scroll_down()
        self.type_text(self.CITY_INPUT, city)
        self.type_text(self.ZIP_CODE_INPUT, zip_code)
        self.type_text(self.COUNTRY_INPUT, country)
        self.click(self.TO_PAYMENT_BTN)

    def fill_payment_and_review(self, card_name, card_number, expiry, cvv):
        # Anchor on Card Number field first so we know the Payment screen finished mounting
        self.wait.until(EC.visibility_of_element_located(self.CARD_NUMBER_INPUT))
        self.type_text(self.CARD_NAME_INPUT, card_name)
        self.type_text(self.CARD_NUMBER_INPUT, card_number)
        self.type_text(self.EXPIRATION_INPUT, expiry)
        self.type_text(self.SECURITY_CODE_INPUT, cvv)
        self.click(self.REVIEW_ORDER_BTN)

    def place_order(self):
        self.click(self.PLACE_ORDER_BTN)

    def is_order_complete(self) -> bool:
        return self.is_visible(self.CHECKOUT_COMPLETE_BANNER)
