from appium.webdriver.common.appiumby import AppiumBy
from .base_page import BasePage
import time

class CheckoutPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.checkout_title = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/checkoutTitleTV")'
        self.shipping_address_subtitle = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/enterShippingAddressTV")'
        self.payment_button = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/paymentBtn")'

        # error element locators
        self.full_name_error = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/fullNameErrorTV")'
        self.address_line1_error = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/address1ErrorTV")'
        self.city_error = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/cityErrorTV")'
        self.zip_code_error = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/zipErrorTV")'
        self.country_error = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/countryErrorTV")'

        # field locators
        self.full_name_field = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/fullNameET")'

        self.address_line1_field = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/address1ET")'

        self.address_line2_field = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/address2ET")'

        self.city_field = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/cityET")'

        self.state_region_field = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/stateET")'

        self.zip_code_field = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/zipET")'

        self.country_field = 'new UiSelector().resourceId("com.saucelabs.mydemoapp.android:id/countryET")'

    def get_title_on_checkout_page(self):
        return self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.checkout_title)
    
    def get_subtitle_on_checkout_page(self):
        return self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.shipping_address_subtitle)

    def get_full_name_error(self):
        return self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.full_name_error)
    
    def get_address_line1_error(self):
        return self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.address_line1_error)
    
    def get_city_error(self):
        return self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.city_error)
    
    def get_zip_code_error(self):
        return self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.zip_code_error)

    def get_country_error(self):
        return self.get_element_text(AppiumBy.ANDROID_UIAUTOMATOR, self.country_error)
    
    def click_payment_button(self):
        self.click_element(AppiumBy.ANDROID_UIAUTOMATOR, self.payment_button)
    
    def insert_full_name(self, text):
        self.send_keys_to_element(AppiumBy.ANDROID_UIAUTOMATOR, self.full_name_field, text)
    def insert_address_line1(self, text):
        self.send_keys_to_element(AppiumBy.ANDROID_UIAUTOMATOR, self.address_line1_field, text)
    def insert_address_line2(self, text):
        self.send_keys_to_element(AppiumBy.ANDROID_UIAUTOMATOR, self.address_line2_field, text)
    def insert_state_region(self, text):
        self.send_keys_to_element(AppiumBy.ANDROID_UIAUTOMATOR, self.state_region_field, text)
    def insert_city(self, text):
        self.send_keys_to_element(AppiumBy.ANDROID_UIAUTOMATOR, self.city_field, text)
    def insert_country(self, text):
        self.send_keys_to_element(AppiumBy.ANDROID_UIAUTOMATOR, self.country_field, text)
    def insert_zipcode(self, text):
        self.send_keys_to_element(AppiumBy.ANDROID_UIAUTOMATOR, self.zip_code_field, text)