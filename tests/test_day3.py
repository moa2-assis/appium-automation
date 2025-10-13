import json
import pytest
from pathlib import Path
import time
from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.login_page import LoginPage
from pages.checkout_page import CheckoutPage
from pages.payment_method import PaymentMethod
from pages.review_order_page import ReviewOrderPage

expected_backpack_name = ""
expected_backpack_price_string = ""
expected_backpack_price_numeric = ""
expected_product_quantity = ""

@pytest.mark.usefixtures("load_capabilities")
def test_appium_automacao(driver, load_capabilities):
    # 1 - Start the application and ensure that the home screen has loaded.
    home_page = HomePage(driver)
    product_page = ProductPage(driver)
    cart_page = CartPage(driver)
    login_page = LoginPage(driver)
    checkout_page = CheckoutPage(driver)
    payment_method = PaymentMethod(driver)
    review_order_page = ReviewOrderPage(driver)

    expected_backpack_name = home_page.get_backpack_title(load_capabilities=load_capabilities)
    expected_backpack_price_string = home_page.get_product_price_on_home_page(
        load_capabilities=load_capabilities
    )
    expected_backpack_price_aux = expected_backpack_price_string.replace("$", "").strip()
    expected_backpack_price_numeric = float(expected_backpack_price_aux)

    expected_product_page_title = expected_backpack_name
    time.sleep(1)

    assert home_page.get_home_page_title() == load_capabilities["expected_titles"]["home_page"], f"Expected title to be '{load_capabilities['expected_titles']['home_page']}', but got '{home_page.get_home_page_title()}'"

    # 2 - SWITCH_SCREEN Select the product Sauce Labs Backpack (orange) from the list of products
    time.sleep(1)
    home_page.select_backpack(load_capabilities=load_capabilities)
    time.sleep(1)

    # 3 - Validate that the product page opened corresponds to the correct product
    assert expected_backpack_name == product_page.get_title_on_product_page(), f"Expected product title to be {expected_backpack_name}, but got {product_page.get_title_on_product_page()}"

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
    assert load_capabilities["expected_titles"]["cart_page"] == cart_page.get_title_on_cart_page(), f'Expected cart page title to be {load_capabilities["expected_titles"]["cart_page"]}, but got {cart_page.get_title_on_cart_page()}.'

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
    assert load_capabilities["expected_titles"]["login_page"] == login_page.get_title_on_login_page(), f"Expected login screen title to be '{load_capabilities['expected_titles']['login_page']}', but got '{login_page.get_title_on_login_page()}'"


    # 19 - Try to log in without entering Username and Password and validate the error in the Username field
    login_page.click_login_button()

    assert load_capabilities["expected_field_errors"]["username_field"] == login_page.get_username_error_text(), f"Expected username error to be '{load_capabilities['expected_field_errors']['username_field']}', but got '{login_page.get_username_error_text()}'"

    # 20 - Try to log in without entering Password and validate the error in the Password field (insert login first)
    login_page.insert_first_username()
    login_page.click_login_button()
    time.sleep(0.5)
    
    assert load_capabilities["expected_field_errors"]["password_field"] == login_page.get_password_error_text(), f"Expected password error to be '{load_capabilities['expected_field_errors']['password_field']}', but got '{login_page.get_password_error_text()}'"

    # 21 - Capture the first Username from the Usernames list at the bottom of the screen and enter this value in the Username field
    login_page.insert_first_username()
    
    # 22 - Capture the Password from the Password list at the bottom of the screen and enter this value in the Password 
    login_page.insert_first_password()

    # 23 - SWITCH_SCREEN Click on the Login button
    login_page.click_login_button()
    time.sleep(0.5)

    # 24 - Validate that the Checkout, Shipment Address screen has been displayed
    assert checkout_page.get_title_on_checkout_page() == load_capabilities["expected_titles"]["checkout_page"], f"Expected checkout title to be '{load_capabilities['expected_titles']['checkout_page']}', but got '{checkout_page.get_title_on_checkout_page()}'"

    assert checkout_page.get_subtitle_on_checkout_page() == load_capabilities["expected_titles"]["checkout_page_subtitle"], f"Expected shipping address subtitle to be '{load_capabilities['expected_titles']['checkout_page_subtitle']}', but got '{checkout_page.get_subtitle_on_checkout_page()}'"

    # 25 - SWITCH_SCREEN Enter information in all the form fields and proceed to payment.
    # 26 - PLUS: Validate all the required fields and their errors when trying to submit the payment without entering these fields
    checkout_page.click_payment_button()
    
    # error assert
    assert checkout_page.get_full_name_error() == load_capabilities["expected_field_errors"]["full_name_field"], f"Expected full name field error to be '{load_capabilities['expected_field_errors']['full_name_field']}', but got '{checkout_page.get_full_name_error()}'"

    assert checkout_page.get_address_line1_error() == load_capabilities["expected_field_errors"]["adress_line1"], f"Expected address line 1 field error to be '{load_capabilities['expected_field_errors']['adress_line1']}', but got '{checkout_page.get_address_line1_error()}'"

    assert checkout_page.get_city_error() == load_capabilities["expected_field_errors"]["city"], f"Expected city field error to be '{load_capabilities['expected_field_errors']['city']}', but got '{checkout_page.get_city_error()}'"

    assert checkout_page.get_zip_code_error() == load_capabilities["expected_field_errors"]["zip_code"], f"Expected zip code field error to be '{load_capabilities['expected_field_errors']['zip_code']}', but got '{checkout_page.get_zip_code_error()}'"

    assert checkout_page.get_country_error() == load_capabilities["expected_field_errors"]["country"], f"Expected country field error to be '{load_capabilities['expected_field_errors']['country']}', but got '{checkout_page.get_country_error()}'"

    # send keys to fields
    checkout_page.insert_full_name(load_capabilities["shipment"]["full_name"])
    checkout_page.insert_address_line1(load_capabilities["shipment"]["address_line_1"])
    checkout_page.insert_address_line2(load_capabilities["shipment"]["address_line_2"])
    checkout_page.insert_state_region(load_capabilities["shipment"]["state_region"])
    checkout_page.insert_city(load_capabilities["shipment"]["city"])
    checkout_page.insert_country(load_capabilities["shipment"]["country"])
    checkout_page.insert_zipcode(load_capabilities["shipment"]["zip_code"])

    checkout_page.click_payment_button()

    # 27 - Validate that the Checkout, Payment screen has been displayed
    assert payment_method.get_title_on_payment_method() == load_capabilities["expected_titles"]["checkout_payment"], f"Expected payment method title to be '{load_capabilities['expected_titles']['checkout_payment']}', but got '{payment_method.get_title_on_payment_method()}'"

    assert payment_method.get_subtitle_on_payment_method() == load_capabilities["expected_titles"]["checkout_payment_subtitle"], f"payment method subtitle to be '{load_capabilities['expected_titles']['checkout_payment_subtitle']}', but got '{payment_method.get_subtitle_on_payment_method()}'"

    # 28 - Enter the values in the corresponding fields and keep the check-box selected
    # 29 - PLUS: Validate all mandatory fields.
    payment_method.click_review_order_button()

    # errors
    assert payment_method.get_card_name_error() == load_capabilities["expected_field_errors"]["card_name"], f"Expected card name field error to be '{load_capabilities['expected_field_errors']['card_name']}', but got '{payment_method.get_card_name_error()}'"

    assert payment_method.get_card_number_element_size() > 0, f"Expected card number error element to be present, but it was not found."

    assert payment_method.get_expiration_date_error() == load_capabilities["expected_field_errors"]["card_expiration_date"], f"Expected card expiration date field error to be '{load_capabilities['expected_field_errors']['card_expiration_date']}', but got '{payment_method.get_expiration_date_error()}'"

    assert payment_method.get_security_code_error() == load_capabilities["expected_field_errors"]["card_security_code"], f"Expected card security number field error to be '{load_capabilities['expected_field_errors']['card_security_code']}', but got '{payment_method.get_security_code_error()}'"

    # send keys
    payment_method.insert_card_name(load_capabilities["card"]["card_full_name"])

    payment_method.insert_card_number(load_capabilities["card"]["card_number"])

    payment_method.insert_card_expiration_date(load_capabilities["card"]["card_expiration_date"])

    payment_method.insert_card_security_code(load_capabilities["card"]["card_secutiry_code"])

    # 30 - PLUS: Uncheck the Checkbox and Validate all required fields and their errors when trying to submit the payment without entering these fields. (skipped)
    payment_method.click_billing_checkbox()
    time.sleep(0.5)
    payment_method.scroll_screen_down()
    payment_method.scroll_screen_down()
    time.sleep(0.5)
    payment_method.click_review_order_button()

    # error assert
    assert payment_method.get_billing_full_name_error() == load_capabilities["expected_field_errors"]["full_name_field"], f"Expected billing full name field error to be '{load_capabilities['expected_field_errors']['full_name_field']}', but got '{payment_method.get_billing_full_name_error()}'"

    assert payment_method.get_billing_address_line1_error() == load_capabilities["expected_field_errors"]["adress_line1"], f"Expected billing address line 1 field error to be '{load_capabilities['expected_field_errors']['adress_line1']}', but got '{payment_method.get_billing_address_line1_error()}'"

    assert payment_method.get_billing_city_error() == load_capabilities["expected_field_errors"]["city"], f"Expected billing city field error to be '{load_capabilities['expected_field_errors']['city']}', but got '{payment_method.get_billing_city_error()}'"

    assert payment_method.get_billing_zip_code_error() == load_capabilities["expected_field_errors"]["zip_code"], f"Expected billing zip code field error to be '{load_capabilities['expected_field_errors']['zip_code']}', but got '{payment_method.get_billing_zip_code_error()}'"

    assert payment_method.get_billing_country_error() == load_capabilities["expected_field_errors"]["country"], f"Expected billing country field error to be '{load_capabilities['expected_field_errors']['country']}', but got '{payment_method.get_billing_country_error()}'"

    # send keys to fields
    payment_method.insert_billing_full_name(load_capabilities["billing"]["full_name"])
    payment_method.insert_billing_address_line1(load_capabilities["billing"]["address_line_1"])
    payment_method.insert_billing_address_line2(load_capabilities["billing"]["address_line_2"])
    payment_method.insert_billing_state_region(load_capabilities["billing"]["state_region"])
    payment_method.insert_billing_city(load_capabilities["billing"]["city"])
    payment_method.insert_billing_country(load_capabilities["billing"]["country"])
    payment_method.insert_billing_zipcode(load_capabilities["billing"]["zip_code"])
    time.sleep(0.5)

    # 31 - Proceed to the review by clicking on the Review Order button
    payment_method.click_review_order_button()

    # 32 - Validate that the Checkout, Review your order screen has been displayed.
    assert review_order_page.get_title_on_review_your_order_page() == load_capabilities["expected_titles"]["review_order"], f"Expected review order page title to be '{load_capabilities['expected_titles']['review_order']}', but got '{review_order_page.get_title_on_review_your_order_page()}'"

    assert review_order_page.get_subtitle_on_review_your_order_page() == load_capabilities["expected_titles"]["review_order_subtitle"], f"Expected review order page subtitle to be '{load_capabilities['expected_titles']['review_order_subtitle']}', but got '{review_order_page.get_subtitle_on_review_your_order_page()}'"

    # 34 - Validate the product's unit information such as Name and Value
    assert review_order_page.get_product_name() == load_capabilities["Products"]["name"], f"Expected review order page title to be '{load_capabilities['Products']['name']}', but got '{review_order_page.get_product_name()}'"

    assert review_order_page.return_numeric_product_price() == expected_backpack_price_numeric, f"Expected review order page title to be '{expected_backpack_price_numeric}', but got '{review_order_page.return_numeric_product_price()}'"

    # 33 - Validate that the Deliver Address and Payment Method (and billing*) information is correct
    review_order_page.scroll_screen_down()
    review_order_page.scroll_screen_down()
    time.sleep(1)

    