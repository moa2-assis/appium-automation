import pytest
import time
from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.login_page import LoginPage
from pages.checkout_page import CheckoutPage

expected_home_page_title = "Products"
expected_product_page_title = ""
expected_cart_page_title = "My Cart"
expected_login_page_title = "Login"
expected_checkout_page_title = "Checkout"
expected_checkout_page_subtitle = "Enter a shipping address"

backpack_to_test = "orange"
expected_backpack_name = ""
expected_backpack_price_string = ""
expected_backpack_price_numeric = ""
expected_product_quantity = ""

expected_username_text_error = "Username is required"
expected_password_text_error = "Password is required."

# @pytest.mark.parametrize("data", load_json_data("data/appium_test_day3.json"))
def test_product_selection(driver):
    # 1 - Start the application and ensure that the home screen has loaded.
    home_page = HomePage(driver)
    product_page = ProductPage(driver)
    cart_page = CartPage(driver)
    login_page = LoginPage(driver)
    checkout_page = CheckoutPage(driver)

    expected_backpack_name = home_page.get_backpack_title(backpack_to_test)
    expected_backpack_price_string = home_page.get_product_price_on_home_page()
    expected_backpack_price_aux = expected_backpack_price_string.replace("$", "").strip()
    expected_backpack_price_numeric = float(expected_backpack_price_aux)

    expected_product_page_title = expected_backpack_name
    time.sleep(1)

    assert home_page.get_home_page_title() == expected_home_page_title, f"Expected title to be {expected_home_page_title}, but got {home_page.get_home_page_title()}"

    # 2 - SWITCH_SCREEN Select the product Sauce Labs Backpack (orange) from the list of products
    home_page.select_backpack(backpack_to_test)
    time.sleep(1)

    # 3 - Validate that the product page opened corresponds to the correct product
    assert expected_product_page_title == product_page.get_title_on_product_page(), f"Expected product title to be {expected_product_page_title}, but got {product_page.get_title_on_product_page()}"

    # 4 - Decrease the quantity of products by pressing '-' and validate that the quantity has decreased by 1 unit
    product_page.set_quantity_to_zero()
    product_page.increase_quantity()
    quantity_before_decrease = product_page.get_product_page_quantity()
    expected_difference = product_page.decrease_and_return_difference(quantity_before_decrease)

    assert expected_difference == 1, f"Expected difference after decrease to be 1, but got {expected_difference}"

    # 5 - Also validate that when you reach zero quantity of products the Add to cart button will become inactive.
    product_page.set_quantity_to_zero()
    assert product_page.check_cart_button_state() == "false", f"Expected 'Add to Cart' button state to be 'false' (which means disabled), but got {product_page.check_cart_button_state()} instead."

    # 6 - Increase the quantity of products by pressing '+' and check that the quantity has increased by 1 unit
    product_page.set_quantity_to_zero()
    quantity_before_increase = product_page.get_product_page_quantity()
    expected_difference = product_page.increase_and_return_difference(quantity_before_increase)

    assert expected_difference == 1, f"Expected difference after increase to be 1, but got {expected_difference}"

    #7 - Also check that when you reach more than zero units the Add to cart button will become active
    product_page.set_quantity_to_zero()
    product_page.increase_quantity()
    assert product_page.check_cart_button_state() == "true", f"Expected 'Add to Cart' button state to be 'true' (which means enabled), but got {product_page.check_cart_button_state()} instead."

    # 8 - Add another unit by pressing + (make sure you have 2 units and click on the Add to cart button).
    product_page.set_quantity_to_2()
    expected_product_quantity = product_page.get_product_page_quantity()
    product_page.add_to_cart()

    # 9 - Validate that a circle has appeared in the cart icon informing you of the exact number of items you have added to the cart
    assert expected_product_quantity == product_page.get_number_of_items_on_cart(), f'Expected {expected_product_quantity} items, but got {product_page.get_number_of_items_on_cart()}'

    # 10 - SWITCH_SCREEN Open the cart page by clicking on the cart icon
    product_page.click_cart_icon()
    time.sleep(1)

    # 11 - Validate that the My Cart screen has been opened
    assert expected_cart_page_title == cart_page.get_title_on_cart_page(), f'Expected cart page title to be {expected_cart_page_title}, but got{cart_page.get_title_on_cart_page()}.'

    # 12 - Validate that your product is correct
    assert expected_backpack_name == cart_page.get_product_name_on_cart_page(), f'Expected product name on cart page to be {expected_backpack_name}, but got{cart_page.get_product_name_on_cart_page()}.'

    # 13 - Validate that the unit price is as expected
    assert expected_backpack_price_numeric == cart_page.get_unit_price_on_cart_page(), f"Expected product price on cart page to be {expected_backpack_price_numeric}, but got {cart_page.get_unit_price_on_cart_page()}"

    # 14 - Validate that the quantity of products is correct in the field below the product photo
    assert expected_product_quantity == cart_page.get_product_quantity_on_cart_page(), f"Expected product quantity on cart page to be {expected_product_quantity}, but got {cart_page.get_product_quantity_on_cart_page()}."

    # 15 - Validate that the quantity is correct in the Total: x Items field
    assert expected_product_quantity == cart_page.get_total_quantity_on_cart_page(), f"Expected total items to be '{expected_product_quantity}', but got '{cart_page.get_total_quantity_on_cart_page()}'"

    # 16 - Validate that the total value of the purchase is as expected for 2 units of the product
    assert cart_page.get_expected_total_price(expected_product_quantity, expected_backpack_price_numeric) == cart_page.get_total_price_on_cart_page(), f"Expected total price to be {cart_page.get_expected_total_price(expected_product_quantity, expected_backpack_price_numeric)}, but got {cart_page.get_total_price_on_cart_page()}"

    # 17 - SWITCH_SCREEN Click on the Proceed To Checkout button
    cart_page.click_proceed_to_checkout()

    # 18 - Validate that the Login screen has been displayed
    assert expected_login_page_title == login_page.get_title_on_login_page(), f"Expected login screen title to be '{expected_login_page_title}', but got '{login_page.get_title_on_login_page()}'"

    # 19 - Try to log in without entering Username and Password and validate the error in the Username field
    login_page.click_login_button()

    assert expected_username_text_error == login_page.get_username_error_text(), f"Expected username error to be '{expected_username_text_error}', but got '{login_page.get_username_error_text()}'"

    # 20 - Try to log in without entering Password and validate the error in the Password field (insert login first)
    login_page.insert_first_username()
    login_page.click_login_button()
    time.sleep(0.5)
    
    assert expected_password_text_error == login_page.get_password_error_text(), f"Expected password error to be '{expected_password_text_error}', but got '{login_page.get_password_error_text()}'"

    # 21 - Capture the first Username from the Usernames list at the bottom of the screen and enter this value in the Username field
    login_page.insert_first_username()
    
    # 22 - Capture the Password from the Password list at the bottom of the screen and enter this value in the Password 
    login_page.insert_first_password()

    # 23 - SWITCH_SCREEN Click on the Login button
    login_page.click_login_button()
    time.sleep(0.5)

    # 24 - Validate that the Checkout, Shipment Address screen has been displayed
    assert checkout_page.get_title_on_checkout_page() == expected_checkout_page_title, f"Expected checkout title to be '{expected_checkout_page_title}', but got '{checkout_page.get_title_on_checkout_page()}'"

    assert checkout_page.get_subtitle_on_checkout_page() == expected_checkout_page_subtitle, f"Expected shipping address subtitle to be '{expected_checkout_page_subtitle}', but got '{checkout_page.get_subtitle_on_checkout_page()}'"
