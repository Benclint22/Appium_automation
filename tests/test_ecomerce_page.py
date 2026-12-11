from pages.catalog_page import CatalogPage
from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_locked_out_user_cannot_login(driver):
    catalog = CatalogPage(driver)
    login_page = LoginPage(driver)

    assert catalog.is_loaded(), "Catalog screen did not load!"
    catalog.open_login_screen()
    login_page.login("alice@example.com", "10203040")

    assert login_page.is_locked_out_error_displayed(), "Locked-out error message was not shown!"


def test_valid_user_completes_full_checkout(driver):
    catalog = CatalogPage(driver)
    login_page = LoginPage(driver)
    product_page = ProductPage(driver)
    cart_page = CartPage(driver)
    checkout_page = CheckoutPage(driver)

    catalog.open_login_screen()
    login_page.login("bob@example.com", "10203040")
    assert catalog.is_loaded(), "Did not return to Catalog after valid login!"

    catalog.select_backpack()
    product_page.add_to_cart()
    assert "1" in catalog.get_cart_count_text(), "Cart badge did not update to 1!"

    catalog.open_cart()
    cart_page.proceed_to_checkout()
    checkout_page.fill_shipping_and_continue(
        full_name="Benjamin Nwanoruo",
        address="12 Victoria Island Way",
        city="Lagos",
        zip_code="101241",
        country="Nigeria",
    )
    checkout_page.fill_payment_and_review(
        card_name="Benjamin Nwanoruo",
        card_number="325812657568789",
        expiry="03/28",
        cvv="123",
    )
    checkout_page.place_order()

    assert checkout_page.is_order_complete(), "Checkout Complete screen was not displayed!"
