from appium.webdriver.common.appiumby import AppiumBy
from .base_page import BasePage
import time

class PaymentMethod(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.payment_method_title = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/enterPaymentTitleTV")'
        self.payment_method_subtitle = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/enterPaymentMethodTV")'
        self.review_order_button = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/paymentBtn")'
        self.billing_checkbox = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/billingAddressCB")'

        # card error element locators
        self.card_name_error = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/nameErrorTV")'
        self.card_number_error = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/cardNumberErrorIV")'
        self.card_expiration_date_error = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/expirationDateErrorTV")'
        self.card_security_code_error = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/securityCodeErrorTV")'

        # card field locators
        self.card_name_field = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/nameET")'
        self.card_number_field = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/cardNumberET")'
        self.card_expiration_date_field = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/expirationDateET")'
        self.card_security_code_field = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/securityCodeET")'

        # billing error element locators
        self.billing_full_name_error = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/fullNameErrorTV")'
        self.billing_address_line1_error = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/address1ErrorTV")'
        self.billing_city_error = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/cityErrorTV")'
        self.billing_zip_code_error = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/zipErrorTV")'
        self.billing_country_error = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/countryErrorTV")'

        # billing field locators
        self.billing_full_name_field = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/fullNameET")'

        self.billing_address_line1_field = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/address1ET")'

        self.billing_address_line2_field = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/address2ET")'

        self.billing_city_field = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/cityET")'

        self.billing_state_region_field = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/stateET")'

        self.billing_zip_code_field = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/zipET")'

        self.billing_country_field = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/countryET")'

    def get_title_on_payment_method(self):
        return self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.payment_method_title)
    
    def get_subtitle_on_payment_method(self):
        return self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.payment_method_subtitle)

    def get_card_name_error(self):
        return self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.card_name_error)
    
    def get_card_number_element_size(self):
        return self.find_elements_size(AppiumBy.ANDROID_UIAUTOMATOR, self.card_number_error)
    
    def get_expiration_date_error(self):
        return self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.card_expiration_date_error)
    
    def get_security_code_error(self):
        return self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.card_security_code_error)
    
    def click_review_order_button(self):
        self.click_element(AppiumBy.ANDROID_UIAUTOMATOR, self.review_order_button)
    
    def insert_card_name(self, text):
        self.send_keys_to_element(AppiumBy.ANDROID_UIAUTOMATOR, self.card_name_field, text)
    
    def insert_card_number(self, text):
        self.send_keys_to_element(AppiumBy.ANDROID_UIAUTOMATOR, self.card_number_field, text)

    def insert_card_expiration_date(self, text):
        self.send_keys_to_element(AppiumBy.ANDROID_UIAUTOMATOR, self.card_expiration_date_field, text)

    def insert_card_security_code(self, text):
        self.send_keys_to_element(AppiumBy.ANDROID_UIAUTOMATOR, self.card_security_code_field, text)

    def click_billing_checkbox(self):
        self.click_element(AppiumBy.ANDROID_UIAUTOMATOR, self.billing_checkbox)

    def get_billing_full_name_error(self):
        return self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.billing_full_name_error)
    
    def get_billing_address_line1_error(self):
        return self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.billing_address_line1_error)
    
    def get_billing_city_error(self):
        return self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.billing_city_error)
    
    def get_billing_zip_code_error(self):
        return self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.billing_zip_code_error)

    def get_billing_country_error(self):
        return self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.billing_country_error)
    
    def insert_billing_full_name(self, text):
        self.send_keys_to_element(AppiumBy.ANDROID_UIAUTOMATOR, self.billing_full_name_field, text)
    def insert_billing_address_line1(self, text):
        self.send_keys_to_element(AppiumBy.ANDROID_UIAUTOMATOR, self.billing_address_line1_field, text)
    def insert_billing_address_line2(self, text):
        self.send_keys_to_element(AppiumBy.ANDROID_UIAUTOMATOR, self.billing_address_line2_field, text)
    def insert_billing_state_region(self, text):
        self.send_keys_to_element(AppiumBy.ANDROID_UIAUTOMATOR, self.billing_state_region_field, text)
    def insert_billing_city(self, text):
        self.send_keys_to_element(AppiumBy.ANDROID_UIAUTOMATOR, self.billing_city_field, text)
    def insert_billing_country(self, text):
        self.send_keys_to_element(AppiumBy.ANDROID_UIAUTOMATOR, self.billing_country_field, text)
    def insert_billing_zipcode(self, text):
        self.send_keys_to_element(AppiumBy.ANDROID_UIAUTOMATOR, self.billing_zip_code_field, text)